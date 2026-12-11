# Verdict Panoramique de Sélection Open Source

Une compétence WorkBuddy (Skill) pour la diligence raisonnable complète et le verdict de sélection des projets open source sur GitHub. Elle transforme « peut-on utiliser ce projet, et où se situe-t-il parmi les candidats » en un rapport de diligence raisonnable Markdown reproductible et traçable.

![License: MIT](https://img.shields.io/badge/License-MIT-8CC63F?style=flat-square&labelColor=555F6D) ![Version 1.3.1](https://img.shields.io/badge/Version-1.3.1-9B59B6?style=flat-square&labelColor=555F6D) ![Modes A | B | C](https://img.shields.io/badge/Modes-A%20%7C%20B%20%7C%20C-E74C3C?style=flat-square&labelColor=555F6D) ![Platform WorkBuddy](https://img.shields.io/badge/Platform-WorkBuddy-3498DB?style=flat-square&labelColor=555F6D) ![Platform Claude Code](https://img.shields.io/badge/Platform-Claude%20Code-BDC3C7?style=flat-square&labelColor=555F6D) ![Platform Codex · Copilot · Cursor](https://img.shields.io/badge/Platform-Codex%20%C2%B7%20Copilot%20%C2%B7%20Cursor-4B0082?style=flat-square&labelColor=555F6D)

**Langues** : [中文](README.md) · [English](README_en.md) · [Français](README_fr.md) · [Русский](README_ru.md) · [日本語](README_ja.md) · [한국어](README_ko.md)

---

## Ce que cela résout

- **Lequel choisir** : comparer les candidats dans un même scénario d'utilisation et rendre un verdict ADOPT / BORROW / BUILD.
- **Peut-on l'utiliser** : vérifier la licence, la propriété intellectuelle, la sécurité, l'activité et l'adoption en production ; séparer les vetoes fermes des signaux de risque.
- **Vaut-il la peine d'approfondir** : un balayage rapide de dix minutes produisant un positionnement en une phrase et un aperçu de santé.
- **Rapports traçables** : chaque conclusion cite un chemin de fichier source, un champ d'API, une version/tag ou un numéro d'issue/PR ; si la preuve manque, écrire « non observé ».

## Trois modes

| Mode | Nom | Objectif | Question typique |
|---|---|---|---|
| A | Diligence de sélection | Cartographie des concurrents → examen de la cible → comparaison → verdict | « Peut-on l'utiliser », « lequel », « comment se compare-t-il » |
| B | Audit technique approfondi | Architecture, qualité du code, tests, dépendances, chaîne d'approvisionnement, gradation des risques | « Examiner fichier par fichier », « audit de sécurité » |
| C | Balayage rapide | README, page d'accueil, LICENSE, titres récents de releases/issues, répertoires de premier niveau | « Jeter un œil », « balayage de dix minutes » |

Si l'intention n'est pas claire et que l'information est insuffisante, exécuter d'abord C, puis demander s'il faut passer à A ou B.

## Discipline fondamentale

1. Distinguer **fait / inférence / non observé** ; ne jamais combler les lacunes par « probablement » ou « habituellement ».
2. Étiquettes de certitude : élevée = directement vérifiable ; moyenne = plusieurs signaux indirects cohérents ; faible = un seul signal faible ou une inférence.
3. Ancrer les comparaisons dans le même scénario et le même niveau d'abstraction ; classer avant de comparer une bibliothèque à un framework ou un SDK à un SaaS.
4. Vérifier sur GitHub le `owner/repo` de chaque concurrent cité ; ne jamais inventer de noms de projets, de nombres d'étoiles ou de dates de mémoire.
5. Privilégier les métriques « clavier » aux métriques « souris » : dépendances en production, installations, intégrations et délai de fusion des PR en disent plus que les étoiles.
6. Ne jamais compter deux fois le même fait ; ne retenir qu'une seule de deux métriques réciproques.
7. Un score agrégé unique ne constitue jamais un verdict ; décomposer les scores d'outils en contrôles individuels.
8. Les vetoes fermes (conflit de licence, propriété intellectuelle floue, données falsifiées confirmées, litige central) outrepassent le verdict ; les signaux de risque (mainteneur unique, absence de bilan externe, etc.) sont consignés séparément.

## Écosystème d'outils (observé le 2026-12-10)

| Dimension | Outil / source |
|---|---|
| Métriques de base et activité | OpenSSF Scorecard, GitHub REST ; `scripts/collect_repo_facts.py` de ce dépôt |
| Communauté et gouvernance | Métriques CHAOSS (chaoss/metrics, chaoss/grimoirelab) |
| Conformité des licences | licensee, FOSSology, ORT |
| Dépendances et chaîne d'approvisionnement | OWASP dep-scan, OpenSCA-cli |
| Découverte de concurrents | topics/recherche GitHub, listes Awesome, sections Alternatives des README |
| Méthodes empruntées | oss-investment-scorecard, 9Lens, repo-analyzer, repo-analyst, github-repo-intro |

Deux éléments de la capture de référence (`repo-tech-due-diligence-prompt` et une variante de `repo-analyzer` avec score de confiance DeFi) n'ont pas de dépôt vérifiable sur GitHub ; leurs méthodes ont été absorbées mais elles ne figurent pas comme outils vérifiés.

## Démarrage rapide

### Dans WorkBuddy

Placez le répertoire de cette compétence dans le dossier skills de WorkBuddy, puis dites :

```
Utiliser Verdict Panoramique de Sélection Open Source pour étudier owner/repo dans un scénario de dépendance backend en production, produire un rapport Markdown
```

### Dans Claude Code (Anthropic)

Claude Code prend en charge nativement les compétences personnalisées au format `SKILL.md`. Copiez tout le répertoire de la compétence dans votre dossier de compétences personnel (disponible dans tous les projets) :

```bash
cp -r oss-selection-landscape-verdict ~/.claude/skills/
```

Vous pouvez aussi le placer dans `.claude/skills/` du projet courant pour le limiter à ce projet et le partager avec le dépôt.

Deux façons de l'invoquer une fois installé :

```bash
# 1. Commande slash (appel direct)
/oss-selection-landscape-verdict étudier owner/repo comme dépendance backend en production

# 2. Langage naturel, chargement automatique quand la description du frontmatter correspond
Utiliser Verdict Panoramique de Sélection Open Source pour étudier owner/repo et produire un rapport Markdown
```

Claude Code utilise le `name` du frontmatter comme nom de commande et la `description` pour décider du chargement automatique ; le corps se trouve dans `SKILL.md`, tandis que `references/` et `scripts/` sont lus à la demande sans consommer de contexte à l'avance.

### Dans d'autres agents (OpenAI Codex, GitHub Copilot, Cursor, Gemini CLI)

Ces outils ne chargent pas les répertoires de compétences à la demande ; ils lisent `AGENTS.md` à la racine du projet (standard ouvert de directives géré par l'Agentic AI Foundation sous l'égide de la Linux Foundation, pris en charge par Codex, Copilot, Cursor, Gemini CLI, etc.). Procédure :

1. Créez `AGENTS.md` à la racine du projet et insérez-y le corps de `SKILL.md` de cette compétence (au minimum la discipline des preuves et le flux des modes A/B/C).
2. Donnez la tâche en langage naturel : « Suivez le flux Verdict Panoramique de Sélection Open Source dans AGENTS.md pour étudier owner/repo et produire un rapport Markdown ».

Deux limites : `AGENTS.md` est injecté intégralement au démarrage de la session, sans chargement de fichiers à la demande comme les compétences ; `references/` et `scripts/` doivent donc être nommés explicitement dans la consigne pour être lus. Gemini CLI lit `GEMINI.md` par défaut : définissez `context.fileName` sur `AGENTS.md` ou copiez le contenu dans `GEMINI.md`. Claude Code ne lit pas `AGENTS.md` directement, mais vous pouvez le référencer avec `@AGENTS.md` depuis `CLAUDE.md`.

### Script de collecte de faits

```bash
python scripts/collect_repo_facts.py owner/repo [owner/repo2 ...] --out facts.json
```

Le script n'émet que des faits accompagnés d'URL sources ; les champs manquants valent `null` avec une note de limitation. Traiter les résultats comme des pistes, non comme des conclusions — relire les champs clés avant d'écrire le rapport. Définir `GITHUB_TOKEN` pour augmenter la limite de débit de l'API.

## Structure du répertoire

```
.
├── SKILL.md                          # Instruction principale (autorité à l'exécution)
├── 提示词.md                          # Source originale, archive historique
├── references/
│   ├── evidence-rules.md             # Règles de preuve, veto/signaux de risque, gradation des observations
│   ├── github-research-toolkit.md    # Liste d'outils vérifiés et points d'entrée de commandes
│   ├── mode-a-checklist.md           # Liste de contrôle du mode A
│   ├── mode-b-checklist.md           # Liste de contrôle d'audit du mode B
│   ├── mode-c-checklist.md           # Liste de contrôle du mode C
│   ├── report-template.md            # Modèle de rapport Markdown
│   └── upgrade-log.md                # Journal des versions
└── scripts/
    └── collect_repo_facts.py         # Collecte de faits via GitHub REST
```

## Sortie du rapport

Markdown, titres numérotés, tableaux pour les métriques et comparaisons (dimension / preuve / jugement / certitude). Chaque mode se termine par un résumé de 3 à 5 lignes « si vous ne retenez qu'une chose » ; le rapport complet se termine par une section « limites de vérification ». Le mode A inclut un tableau de notation 0–5 sur six dimensions : chaque note est ancrée sur des preuves et les dimensions sans preuve restent vides ; les pondérations de scénario avec test de sensibilité ±20 % sont incluses, et le total pondéré n'est qu'une ligne de référence, jamais le verdict.

## Maintenance

Avant de modifier la compétence, créer une sauvegarde zip du répertoire complet et vérifier le hachage ; après modification, ajouter version, date, changements et chemin de sauvegarde dans `references/upgrade-log.md`. Ne jamais écraser `提示词.md` directement.
