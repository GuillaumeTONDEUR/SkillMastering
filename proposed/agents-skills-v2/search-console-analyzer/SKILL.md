---
name: search-console-analyzer
description: >
  Analyse les données Search Console de NeedHelp pour identifier les opportunités SEO et
  suivre la progression. Déclencher quand l'utilisateur dit "Search Console", "positions SEO",
  "requêtes organiques", "pages qui rankent", "CTR organique", "impressions Google",
  "mots-clés organiques", "performance SEO", "quelles requêtes", "pages à optimiser", "quick
  wins SEO". Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches search console analyzer, especially NeedHelp growth, SEO, Ads, CRM,
  data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `search-console-analyzer` workflow or asks for a concrete NeedHelp deliverable in the `search console analyzer` domain.

Do not use this skill for generic explanations, unrelated one-off questions, or tasks owned by a narrower skill.

## Operating Protocol

1. Confirm the task maps to this skill and not to a more specific peer.
2. If quality questions arise, read `references/skillmaker-review.md`.
3. Read only the source files needed for the current request.
4. Execute in batches; avoid asking the user to drive each step.
5. Produce the deliverable in the format requested by the user or by the original skill contract.
6. Run the validation gate before final output.

## Validation Gate

- Check that the deliverable exists or is fully included in the response.
- Check that all business claims are grounded in source files, user-provided data, or clearly marked assumptions.
- Check that the recommendation is actionable for a solo Growth Manager without dev resources unless the task explicitly says otherwise.
- Check for stale paths, broken links, missing inputs, and silent placeholders.
- If the result affects spend, SEO pages, CRM sends, tracking, or reporting, separate `ready to execute` from `needs human validation`.

## Eval Requirement

Use `evals/evals.json` for task quality and `evals/trigger-evals.json` for trigger precision before shipping this skill as production-ready. Compare `with_skill` against a `without_skill` baseline; if the skill does not materially improve quality, speed, or reliability, revise or merge it.

---

# Original Instructions

# Search Console Analyzer — NeedHelp

## Quand utiliser ce skill

Pour transformer les données Search Console en actions SEO concrètes — identifier les quick wins, les pages à optimiser, et les opportunités de nouvelles pages.

## 🆕 Mode hebdo automatisé (chantier 3 — 2026-04-28)

**Cron** : `gsc-monday` lundi 8h00 (avant `diane-monday` 8h30).

**Pipeline** :
1. `pull_search_console.py` (cron) → dépose 2 CSV horodatés dans `analyses/search-console/`
2. Diane lance ce skill `#32` en mode `--weekly --output insights-S{N}.md`
3. Output : 1 fichier MD `insights-S{N}.md` avec :
   - 🔼 Top 20 requêtes en hausse vs S-1 (impressions × position)
   - 🔽 Top 20 requêtes en baisse vs S-1
   - 🎯 Opportunités positions 11-20 (juste hors page 1) avec volume ≥ 100 impressions
   - 📉 Pages avec perte de clics > 20% s/s
   - 🆕 Nouvelles requêtes apparues cette semaine
   - 🏆 Rich snippets gagnés/perdus (depuis seo-all-data flags)

**Frontmatter insights-S{N}.md** :
```yaml
status: production
period: S{N} (YYYY-MM-DD à YYYY-MM-DD)
data_sources:
  - seo-data-brute_{date}.csv
  - seo-all-data_{date}.csv
generated_by: search-console-analyzer #32 (hebdo auto)
```

**Théo consume** : via junction `projects/theo-seo/monitor/data/search-console/` (lecture seule). Théo peut référencer dans son brief mercredi (priorisation refresh QAT).

## Contexte

Search Console connecté à BigQuery (mode legacy GT). Pour réduire les coûts BigQuery, depuis 2026-04-28 le pull se fait via Service Account direct sur l'API Search Console (cf `pull_search_console.py`). Le GM peut toujours déposer manuellement des exports si besoin ad-hoc.

## Instructions

### Input

Export Search Console (CSV ou copier-coller) avec : query, page, clicks, impressions, ctr, position.
Période recommandée : 28 derniers jours minimum, 3 mois pour les tendances.

### Analyse

```
## 🔍 Analyse Search Console — [Période]

### Vue d'ensemble
| Métrique | Valeur | vs période préc. |
|----------|--------|-----------------|
| Clics totaux | X | +/- X% |
| Impressions | X | +/- X% |
| CTR moyen | X% | +/- Xpts |
| Position moyenne | X | +/- X |

### 🎯 Quick Wins — Pages en position 4-10 (presque top 3)
| Requête | Page | Position | Impressions | CTR | Action |
|---------|------|----------|-------------|-----|--------|
| [requête] | [url] | X.X | X | X% | Optimiser le title + meta desc pour améliorer le CTR |
| [requête] | [url] | X.X | X | X% | Enrichir le contenu (ajouter 200-300 mots + FAQ) |

*Impact estimé : passer de position 7 à position 3 = +3-5× le trafic*

### 🚀 Opportunités — Position 11-20 (page 2, presque page 1)
| Requête | Page | Position | Impressions | Action |
|---------|------|----------|-------------|--------|
| [requête] | [url] | X | X | Enrichir significativement le contenu + obtenir 2-3 backlinks internes |

### 📉 Pages en déclin (position qui baisse)
| Page | Position actuelle | Position il y a 3 mois | Delta | Action |
|------|------------------|----------------------|-------|--------|
| [url] | X | X | -X | Investiguer : contenu outdated ? Concurrent qui a renforcé ? |

### 🆕 Requêtes sans page dédiée (impressions mais pas de page optimisée)
| Requête | Impressions | Position | Page actuelle | Recommandation |
|---------|-------------|----------|--------------|---------------|
| [requête] | X | X | [page générique] | Créer une page dédiée via Sanity → `seo-sanity-page-builder` |

### 📊 Top 20 requêtes par clics
| # | Requête | Clics | Impressions | CTR | Position |
|---|---------|-------|-------------|-----|----------|
| 1 | [requête] | X | X | X% | X |
| ... |

### ✅ Plan d'action SEO priorisé
| Priorité | Action | Requête/Page | Impact estimé | Effort |
|----------|--------|-------------|---------------|--------|
| 1 | Quick win : optimiser title | [requête] | +X clics/sem | 15 min |
| 2 | Enrichir contenu | [page] | +X clics/sem | 1h |
| 3 | Créer nouvelle page | [requête] | +X clics/sem | 2h via Sanity |
```

### Règles

1. **Quick wins first** — une page en position 5-10 qui gagne 2-3 positions = impact immédiat. Plus rapide que créer une nouvelle page
2. **CTR faible = title/meta desc à retravailler** — si la position est bonne mais le CTR est bas, c'est le title qui ne donne pas envie de cliquer
3. **Volume × position = priorité** — une requête avec 10 000 impressions en position 15 a plus de potentiel qu'une requête avec 100 impressions en position 5
4. **Tendances > snapshots** — comparer sur 3 mois pour voir les vrais mouvements, pas le bruit quotidien
5. **Cannibalisation** — si 2 pages rankent pour la même requête, c'est un problème. Consolider en 1 page + redirect
6. **Lier à Sanity** — chaque action SEO identifiée doit pouvoir être exécutée dans Sanity par le GM sans dev

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/seo-registry.md` — Pages SEO existantes et mots-clés ciblés
2. `wiki/concepts/seo/seo-needhelp-strategy.md` — Stratégie SEO
3. `raw/integrated/Outils/Sanity-CMS-Pages.md` — Pages Sanity existantes

### Écrire APRÈS production
1. Rapport → `projects/theo-seo/articles/search-console-YYYY-MM-DD.md`
2. Daily note → `raw/daily/YYYY-MM-DD.md`
