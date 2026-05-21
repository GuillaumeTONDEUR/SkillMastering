---
name: ga4-insights-extractor
description: >
  Récupère et analyse les insights Google Analytics 4 (GA4) pour NeedHelp. Extrait les
  métriques comportementales (sessions, engagement, conversions), pages top/bottom, funnels,
  sources de trafic, attribution modéliste GA4. Complète #32 search-console-analyzer (qui
  couvre SC uniquement) côté comportement post-clic. Orchestré par Data-Agent. Use when the
  user asks to execute, audit, generate, prioritize, or improve work that clearly matches ga4
  insights extractor, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social,
  Sanity, or orchestration workflows. Do not trigger for generic definitions, unrelated
  one-off questions, simple factual lookups, or when another more specific NeedHelp skill owns
  the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `ga4-insights-extractor` workflow or asks for a concrete NeedHelp deliverable in the `ga4 insights extractor` domain.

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

# 📈 GA4 Insights Extractor — Skill #69

> **Problème résolu** : #32 couvre Search Console (perf organique pré-clic). GA4 couvre le **comportement post-clic** (engagement, conversion, funnels). Actuellement aucun skill ne lit GA4 directement.

---

## Quand déclencher ce skill

- **Hebdo** : insights GA4 du lundi → intégré dans weekly dashboard (#30)
- **Mensuel** : analyse funnels + cohortes comportementales
- **Ad-hoc** : diagnostic "pourquoi la LP X a un bounce rate élevé ?"
- **Post-release** : mesure d'impact d'une nouvelle page / feature
- **Support Ads-Agent** : tunnel conversion post-clic ad
- **Support SEO-Agent** : comportement post-SERP click
- **Support CRM-Agent** : comportement post-click email (via utm_source=braze)

---

## Ce que fait ce skill

### A. Extraction metrics standard
- **Sessions** (total + par source/medium/campaign)
- **Engagement rate** (Google définit engagement = session > 10s OR event conversion OR ≥ 2 pageviews)
- **Bounce rate** (= 1 - engagement rate en GA4)
- **Pages per session**
- **Avg engagement time**
- **Conversions** (par event : purchase, payment, lead, etc.)
- **Revenue** (si e-commerce branché)

### B. Top / bottom pages
- Top 20 pages par sessions
- Top 20 pages par conversions
- Pages avec **mismatch** (high traffic / low conversion) → alerte potentielle LP à optimiser via `#54 landing-page-optimizer`

### C. Funnels
- Construction de funnels custom (ex: home → demand form → payment)
- Drop-off par étape
- Comparaison desktop / mobile
- Comparaison source (organic / paid / email)

### D. Attribution
- GA4 utilise par défaut **data-driven attribution** (DDA)
- Extraction de la part de chaque canal dans la conversion
- Comparaison DDA vs last-click pour flag les canaux sous-valorisés

### E. Cohortes comportementales
- Cohorte par source d'acquisition
- Rétention comportementale (re-visits J+7, J+30)
- Complément aux cohorts transactionnelles de `#19 cohort-analyzer` (supply/demand)

### F. Anomaly detection
- Compare semaine en cours vs moyenne 4 semaines précédentes
- Flag les déviations > 2σ
- Intégration avec `#60 analytics-anomaly-detector` (si créé — brique candidate)

---

## Workflow type — "Insights GA4 de la semaine"

```
Brief : Pierre → Data-Agent "GA4 insights W17"
  │
  ▼
Tier 0 — Query GA4 via scripts/ga4_client.py (Python direct, ADC)
  ```python
  from scripts.ga4_client import get_overview_metrics, get_top_pages, get_sources_breakdown, get_landing_pages_with_mismatch, PROPERTIES
  overview = get_overview_metrics(PROPERTIES["main"], start_date="2026-04-20", end_date="2026-04-26")
  top_pages = get_top_pages(PROPERTIES["main"], start_date="2026-04-20", end_date="2026-04-26", limit=20)
  sources = get_sources_breakdown(PROPERTIES["main"], start_date="2026-04-20", end_date="2026-04-26")
  flags = get_landing_pages_with_mismatch(PROPERTIES["main"], start_date="2026-04-20", end_date="2026-04-26", min_sessions=500, cvr_threshold=0.5)
  ```
  - Sessions, engagement, conversions W17 vs W16
  - Top/bottom pages
  - Funnels standard (à implémenter dans ga4_client.py au besoin — actuellement `run_report` couvre 90% des cas)
  - Sources breakdown
  │
  ▼
Tier 0 — Analyse + synthèse
  - Rapport MD dans projects/diane-data/analyses/ga4/2026-W17.md
  - Flags d'alertes (ex: "LP /jardin : CVR -35% vs W16")
  - Cross-ref avec SC insights (#32) pour vision pré-clic + post-clic complète
  │
  ▼
Tier 1 — Page Notion Suivi Semaine via #66 platform-publisher(notion)
  │
  ▼
Routage secondaire si alerte détectée :
  - LP flagée → brief SEO-Agent ou via #54
  - Source ad underperformant → brief Ads-Agent
  - Segment email underperformant → brief CRM-Agent
```

---

## Format output GA4 insights

`projects/diane-data/analyses/ga4/YYYY-WXX.md` :

```markdown
---
skill: ga4-insights-extractor
period: W17 (2026-04-20 → 2026-04-26)
extraction_source: mcp-ga4 | bigquery | manual-export
extracted_at: 2026-04-27T10:15:00
---

# GA4 Insights — W17

## Metadata
- Source : mcp-ga4 live query
- Fenêtre conversion : S-3 à S-11 (respect règle 7j)

## Overview
| Métrique | W17 | W16 | Δ | Verdict |
|----------|-----|-----|---|---------|
| Sessions | 125k | 130k | -3.8% | 🟡 |
| Engagement rate | 58% | 62% | -6.5% | 🟠 |
| Conversions | 2.1k | 2.3k | -8.7% | 🟠 |
| Revenue | 98k€ | 105k€ | -6.7% | 🟠 |

## Top pages (by sessions)
[...]

## Bottom pages (mismatch high-traffic / low-conversion)
- /content/lp/jardin : 7057 sess, CVR 0.21% → **flag #54 LP-optimizer**

## Funnel principal (home → demand → payment)
[...]

## Sources breakdown
[...]

## Alertes
- 🟠 CVR LP jardin dégrade → route SEO-Agent
- 🟠 Source "google/cpc" CVR -12% → route Ads-Agent
- 🟡 Engagement mobile -8% vs W16

## Self-eval
[rubric data-sensible seuil 18]
```

---

## Scope d'écriture

```yaml
write_allowed:
  - projects/pierre-strategy/submissions/**
  - projects/diane-data/analyses/ga4/**   # NOUVEAU dossier
  - raw/daily/YYYY-MM-DD.md (section Data-Agent GA4)
```

---

## Data-sensible — seuil 18/20

- Toute métrique GA4 = source datée (query ID, run timestamp)
- Fenêtre conversion respectée (règle 7j NeedHelp)
- Pas d'extrapolation sur échantillons incomplets
- Flag explicite si sampling GA4 activé (GA4 sample si > 500k sessions/propriété)

---

## Dépendances

- **MCP ga4** (optionnel) : si dispo, extraction directe via Google Analytics Data API
- **BigQuery** (fallback) : si GA4 → BQ export configuré, query via SQL
- **Export manuel** : dernière option, GT export CSV depuis GA4 UI

### Si aucune de ces options ne fonctionne
→ Escalade Pierre → Jean → Michel (setup MCP ga4).

---

## Cadence recommandée

| Fréquence | Action |
|-----------|--------|
| Hebdo lundi matin | Insights W-1 pour dashboard (#30) |
| Mensuel | Cohort behavioral + funnel deep dive |
| Ad-hoc | Diagnostic LP ou source sous-performante |
| Scheduled task | Via `pierre-data-agent-weekly` |

---

## ⚠️ Limites

1. **Dépend MCP ga4** ou BQ — setup pas confirmé. Fallback manuel possible mais pas scalable.
2. **Sampling GA4** : au-dessus de 500k sessions, GA4 sample → précision dégradée. Flag si détecté.
3. **Attribution imparfaite** : GA4 data-driven mais walled gardens (Meta, TikTok) limitent visibility
4. **Pas de write GA4** (jamais) — lecture uniquement
5. **RGPD** : ne pas extraire des PII (GA4 ne les expose pas par défaut, mais respecter si custom dimensions)

---

*GA4 Insights Extractor v1.0 — #69 — 2026-04-17*
