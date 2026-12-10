#!/usr/bin/env python3
"""GitHub REST 事实采集器（oss-selection-landscape-verdict）。

只采集可观测事实并附来源 URL，不做任何判断。未取到的字段为 null，禁止推断填充。
仅用 Python 标准库；令牌只读自环境变量，不写入任何输出。

用法：
    python collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
    python collect_repo_facts.py owner/repo --days 90 --skip-search --pretty
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
TOOL_VERSION = "1.0.0"
LINK_LAST_RE = re.compile(r'<[^>]+[?&]page=(\d+)>;\s*rel="last"')


def iso_utc(days):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat(timespec="seconds")


def now_utc():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


class Client:
    def __init__(self, token, timeout=25):
        self.token = token
        self.timeout = timeout
        self.limitations = []

    def request(self, path, params=None):
        """返回 (status, headers, parsed_json_or_None)。不抛异常，错误记入 limitations。"""
        url = API + path
        if params:
            url += "?" + urllib.parse.urlencode(params)
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "oss-selection-landscape-verdict-facts",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                data = json.loads(raw) if raw.strip() else None
                return resp.status, dict(resp.headers.items()), data
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429):
                self.limitations.append(
                    "GitHub API 限流或权限不足（HTTP %s）：%s" % (exc.code, url)
                )
            elif exc.code != 404:
                self.limitations.append("HTTP %s：%s" % (exc.code, url))
            return exc.code, {}, None
        except Exception as exc:  # noqa: BLE001 - 网络异常统一记录，不中断整批
            self.limitations.append("请求失败（%s）：%s" % (type(exc).__name__, url))
            return 0, {}, None


def ev(value, source, note=None):
    item = {"value": value, "source": source}
    if note:
        item["note"] = note
    return item


def collect_one(owner, repo, client, args):
    base = "/repos/%s/%s" % (owner, repo)
    facts = {}
    limitations = []

    status, _, meta = client.request(base)
    if status != 200 or not isinstance(meta, dict):
        facts["repository"] = ev(None, API + base, "HTTP %s，仓库不可访问或认证失败" % status)
        return {"input": "%s/%s" % (owner, repo), "facts": facts, "limitations": ["仓库不可访问：%s/%s（HTTP %s）" % (owner, repo, status)]}

    html = meta.get("html_url", "")
    facts["repository"] = ev({
        "full_name": meta.get("full_name"),
        "html_url": html,
        "created_at": meta.get("created_at"),
        "pushed_at": meta.get("pushed_at"),
        "updated_at": meta.get("updated_at"),
        "archived": meta.get("archived"),
        "fork": meta.get("fork"),
        "owner_type": (meta.get("owner") or {}).get("type"),
        "stars": meta.get("stargazers_count"),
        "forks": meta.get("forks_count"),
        "open_issues_including_prs": meta.get("open_issues_count"),
        "primary_language": meta.get("language"),
        "license_spdx": (meta.get("license") or {}).get("spdx_id"),
        "topics": meta.get("topics"),
        "homepage": meta.get("homepage"),
        "default_branch": meta.get("default_branch"),
    }, API + base, "open_issues_count 含 PR，不能直接当作开放 issue 数")

    # 语言构成（按字节）
    status, _, langs = client.request(base + "/languages")
    facts["languages_bytes"] = ev(
        langs if status == 200 and isinstance(langs, dict) else None,
        API + base + "/languages",
        None if status == 200 else "未取到语言构成",
    )

    # release：近 12 个月数量 + 最近一条
    releases = []
    truncated = False
    for page in range(1, 6):
        status, _, chunk = client.request(base + "/releases", {"per_page": 100, "page": page})
        if status != 200 or not isinstance(chunk, list):
            if page == 1:
                limitations.append("releases 未取到（HTTP %s）" % status)
            break
        releases.extend(chunk)
        if len(chunk) < 100:
            break
        if page == 5:
            truncated = True
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=365)
    recent = []
    for rel in releases:
        stamp = rel.get("published_at") or rel.get("created_at")
        if not stamp:
            continue
        try:
            when = dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        except ValueError:
            continue
        if when >= cutoff:
            recent.append({"tag": rel.get("tag_name"), "published_at": stamp, "html_url": rel.get("html_url")})
    latest = releases[0] if releases else None
    facts["releases"] = ev({
        "count_last_12_months": len(recent) if releases else None,
        "recent": recent,
        "latest": ({"tag": latest.get("tag_name"), "published_at": latest.get("published_at") or latest.get("created_at"), "html_url": latest.get("html_url")} if latest else None),
    }, API + base + "/releases", "最多读取 5 页；结果可能截断" if truncated else None)

    # 近 N 天提交数
    since = iso_utc(args.days)
    commits = []
    commit_truncated = False
    for page in range(1, args.max_pages + 1):
        status, _, chunk = client.request(base + "/commits", {"since": since, "per_page": 100, "page": page})
        if status != 200 or not isinstance(chunk, list):
            if page == 1:
                limitations.append("commits 未取到（HTTP %s）" % status)
            break
        commits.extend(chunk)
        if len(chunk) < 100:
            break
        if page == args.max_pages:
            commit_truncated = True
    facts["commits"] = ev({
        "since": since,
        "days": args.days,
        "count_sampled": len(commits) if commits else (0 if status == 200 else None),
        "truncated_at_cap": commit_truncated,
        "latest_commit_at": (commits[0].get("commit", {}).get("committer", {}).get("date") if commits else None),
    }, API + base + "/commits?since=%s" % urllib.parse.quote(since), "采样上限 %d 页，截断时不是完整计数" % args.max_pages)

    # 贡献者总数：Link rel=last 的 page 值
    status, headers, chunk = client.request(base + "/contributors", {"per_page": 1, "anon": "false"})
    contributors = None
    if status == 200 and isinstance(chunk, list):
        link = headers.get("Link", "") or headers.get("link", "")
        match = LINK_LAST_RE.search(link)
        contributors = int(match.group(1)) if match else len(chunk)
    else:
        limitations.append("contributors 未取到（HTTP %s）" % status)
    facts["contributors_total"] = ev(contributors, API + base + "/contributors?per_page=1", "按 Link rel=last 推断；可能不含匿名贡献者")

    # 关键文件存在性
    presence = {}
    for name in ["LICENSE", "SECURITY.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "ADOPTERS.md", "CHANGELOG.md", "README.md"]:
        status, _, data = client.request(base + "/contents/" + name)
        if status == 200:
            presence[name] = {"present": True, "html_url": (data or {}).get("html_url")}
        elif status == 404:
            presence[name] = {"present": False, "html_url": None}
        else:
            presence[name] = {"present": None, "html_url": None}
    facts["key_files"] = ev(presence, API + base + "/contents/{path}", "present=null 表示未取到，不等于不存在")

    # issue / PR 计数（搜索 API 限流更严，可用 --skip-search 跳过）
    if not args.skip_search:
        counts = {}
        queries = {
            "issues_open": "repo:%s/%s type:issue state:open" % (owner, repo),
            "issues_closed": "repo:%s/%s type:issue state:closed" % (owner, repo),
            "prs_merged": "repo:%s/%s type:pr is:merged" % (owner, repo),
            "prs_open": "repo:%s/%s type:pr state:open" % (owner, repo),
        }
        for key, query in queries.items():
            status, _, data = client.request("/search/issues", {"q": query, "per_page": 1})
            if status == 200 and isinstance(data, dict):
                counts[key] = data.get("total_count")
            else:
                counts[key] = None
        facts["issue_pr_counts"] = ev(counts, API + "/search/issues?q=<query>", "搜索 API 未认证时限流约 10 次/分钟；缺失不等于 0")
    else:
        facts["issue_pr_counts"] = ev(None, None, "已用 --skip-search 跳过")

    return {
        "input": "%s/%s" % (owner, repo),
        "facts": facts,
        "limitations": limitations,
    }


def parse_repo(text):
    value = text.strip().rstrip("/")
    if "github.com/" in value:
        value = value.split("github.com/", 1)[1]
    parts = value.split("/")
    if len(parts) < 2 or not parts[0] or not parts[1]:
        raise ValueError("无法解析仓库：%s（应为 owner/repo 或 GitHub URL）" % text)
    return parts[0], parts[1]


def main():
    parser = argparse.ArgumentParser(description="采集 GitHub 仓库可观测事实（不做判断）")
    parser.add_argument("repos", nargs="+", help="owner/repo 或 GitHub URL，可多个")
    parser.add_argument("--out", default="facts.json", help="输出 JSON 路径")
    parser.add_argument("--days", type=int, default=90, help="提交统计天数，默认 90")
    parser.add_argument("--max-pages", type=int, default=10, help="提交翻页上限，默认 10（每页 100）")
    parser.add_argument("--token-env", default="GITHUB_TOKEN", help="令牌环境变量名，默认 GITHUB_TOKEN")
    parser.add_argument("--skip-search", action="store_true", help="跳过搜索 API 计数，避免限流")
    parser.add_argument("--pretty", action="store_true", help="缩进输出（默认已缩进）")
    args = parser.parse_args()

    token = os.environ.get(args.token_env) or os.environ.get("GH_TOKEN") or ""
    client = Client(token)
    results = []
    for text in args.repos:
        try:
            owner, repo = parse_repo(text)
        except ValueError as exc:
            print("跳过：" + str(exc), file=sys.stderr)
            continue
        results.append(collect_one(owner, repo, client, args))

    payload = {
        "tool": "collect_repo_facts.py v" + TOOL_VERSION,
        "collected_at": now_utc(),
        "authenticated": bool(token),
        "note": "仅事实采集，不含判断。所有未取到字段为 null；禁止凭记忆填充。令牌不会写入输出。",
        "global_limitations": client.limitations,
        "repositories": results,
    }
    with open(args.out, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print("完成 → %s（%d 个仓库）" % (args.out, len(results)))


if __name__ == "__main__":
    main()
