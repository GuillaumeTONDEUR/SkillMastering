---
name: weekly-growth-dashboard
description: >
  Executes the weekly growth dashboard workflow for NeedHelp. Use when the user asks to
  execute, audit, generate, prioritize, or improve work that clearly matches weekly growth
  dashboard, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `weekly-growth-dashboard` workflow or asks for a concrete NeedHelp deliverable in the `weekly growth dashboard` domain.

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

﻿---
name: weekly-growth-dashboard
description: >
  Produit le tableau de bord hebdomadaire du Growth Manager NeedHelp â€” version
  opÃ©rationnelle focalisÃ©e sur les dÃ©cisions Ã  prendre. Plus actionnable que
  le weekly-growth-recap. DÃ©clencher quand l'utilisateur dit "dashboard",
  "oÃ¹ en est-on", "mes KPIs", "tableau de bord", "quoi faire cette semaine",
  "prioritÃ©s de la semaine", "Ã©tat des lieux", "check hebdo".
---

# Weekly Growth Dashboard â€” NeedHelp

## Quand utiliser ce skill

Variante opÃ©rationnelle du `weekly-growth-recap`. Moins de rapport, plus de "voilÃ  oÃ¹ agir cette semaine". PensÃ© pour un Growth Manager solo qui a 5 minutes, pas 30.

> **DiffÃ©rence avec `weekly-growth-recap`** : le recap produit un rapport complet structurÃ© (pour Notion, pour le board, pour archiver â€” prÃ©voir 15-30 min). Ce dashboard produit une page d'action rapide (feux de signalisation + top 3 + tableau KPI) en 5 minutes. Si la demande implique un rapport, une archive Notion, ou un partage avec des tiers â†’ `weekly-growth-recap`. Si c'est juste "qu'est-ce que je dois faire cette semaine" â†’ ce skill.

## DÃ©pendances

Charge `needhelp-brand-context`. Peut chaÃ®ner vers n'importe quel autre skill selon les actions identifiÃ©es.

## Instructions

### Input

N'importe quelle combinaison de donnÃ©es : chiffres collÃ©s, CSV, screenshots, ou mÃªme des bribes ("Google Ads cette semaine : 2000â‚¬ dÃ©pensÃ©s, 45 conversions, CPA 44â‚¬").

### Output â€” Le "5 minutes dashboard"

```
## ðŸŽ¯ Dashboard â€” Semaine [X]

### Cette semaine en 1 phrase
[Ex: "Semaine correcte sur Ads mais CPA en hausse sur montage, RS en pause, SEO stable."]

### ðŸš¦ Feux de signalisation
| Zone | Statut | En 1 mot |
|------|--------|----------|
| Google Ads | ðŸŸ¢ðŸŸ¡ðŸ”´ | [ex: "CPA stable sauf montage IDF"] |
| Facebook Ads | ðŸŸ¢ðŸŸ¡ðŸ”´ | [ex: "Retargeting OK, cold en pause"] |
| SEO / Sanity | ðŸŸ¢ðŸŸ¡ðŸ”´ | [ex: "2 nouvelles pages publiÃ©es"] |
| RS / Contenu | ðŸŸ¢ðŸŸ¡ðŸ”´ | [ex: "0 post cette semaine â€” ðŸ”´"] |
| Email / Braze | ðŸŸ¢ðŸŸ¡ðŸ”´ | [ex: "Newsletter envoyÃ©e, open rate 38%"] |
| Partenaires | ðŸŸ¢ðŸŸ¡ðŸ”´ | [ex: "Campagne Casto en cours"] |

### âš¡ TOP 3 actions de la semaine
| # | Action | Pourquoi | Temps estimÃ© | Skill Ã  utiliser |
|---|--------|---------|-------------|-----------------|
| 1 | [Action la plus urgente/impactante] | [Raison + chiffre] | XX min | `[skill]` |
| 2 | [Action #2] | [Raison] | XX min | `[skill]` |
| 3 | [Action #3] | [Raison] | XX min | `[skill]` |

### ðŸ“Š Chiffres clÃ©s
| MÃ©trique | Cette semaine | Semaine prÃ©c. | Mois en cours | Objectif mensuel |
|----------|-------------|---------------|---------------|-----------------|
| DÃ©pense Ads | â‚¬X | â‚¬X | â‚¬X | â‚¬X |
| Conversions | X | X | X | X |
| CPA moyen | â‚¬X | â‚¬X | â‚¬X | â‚¬X |
| Trafic organique | X | X | X | X |
| Leads partenaires | X | X | X | X |

### ðŸ—“ï¸ Semaine prochaine
- [ ] [TÃ¢che planifiÃ©e #1]
- [ ] [TÃ¢che planifiÃ©e #2]
- [ ] [TÃ¢che planifiÃ©e #3]
```

### RÃ¨gles

1. **Max 1 Ã©cran** â€” si Ã§a nÃ©cessite du scroll, c'est trop long
2. **Actions > mÃ©triques** â€” le GM sait lire un dashboard. Ce dont il a besoin c'est "que faire avec ces chiffres"
3. **Top 3 maximum** â€” un GM seul ne peut pas faire 10 actions par semaine. Focus sur les 3 qui comptent
4. **Estimer le temps** â€” une action de 3h ne sera pas faite si le GM a 1h de libre. ÃŠtre rÃ©aliste
5. **ChaÃ®ner les skills** â€” chaque action doit pointer vers le skill qui aide Ã  l'exÃ©cuter
6. **Zone RS toujours visible** â€” mÃªme si pas de donnÃ©es, montrer le statut (ðŸ”´ = rien publiÃ© cette semaine) pour maintenir l'accountability
7. **CPC YoY Ads toujours visible** - ajouter une ligne ou mini-table `CPC YoY Ads` avec les clusters `Brand`, `Competitor`, `Category`, `PMax`. Seuil rouge: Brand > +25% YoY, Category/PMax > +30% YoY. Si l'export cost/clicks comparable N vs N-1 manque, afficher `blocked_data` au lieu d'inventer. Contrat: `projects/diane-data/analyses/ads/2026-05-20_cpc-yoy-cluster-dashboard-contract.md`.

---

## ðŸ—‚ï¸ Vault Integration

### Lire AU DÃ‰MARRAGE (obligatoire)
1. `wiki/index.md` â€” Vue d'ensemble wiki
2. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` â€” Contexte marque
3. `raw/integrated/Contexte/Insights-Strategiques-2026.md` â€” Chantiers stratÃ©giques
4. `raw/integrated/Notion-Navigation.md` â€” Liens Notion

### Lire SI PERTINENT
- `raw/daily/` â€” Notes quotidiennes de la semaine
- `wiki/concepts/` â€” Pour les KPIs cibles

### Ã‰crire APRÃˆS production
1. Dashboard â†’ `raw/daily/YYYY-MM-DD_weekly-dashboard.md`
2. Page Notion â†’ via MCP Notion
