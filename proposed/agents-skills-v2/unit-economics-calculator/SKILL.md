---
name: unit-economics-calculator
description: >
  Calcule et modélise les unit economics de NeedHelp (LTV, CAC, payback, contribution margin)
  avec le framework Two-Sided spécifique aux marketplaces. Déclencher quand l'utilisateur dit
  "unit economics", "LTV CAC", "payback period", "rentabilité par catégorie", "coût
  d'acquisition", "valeur vie client", "marge de contribution", "économie unitaire", "est-ce
  qu'on est rentable", "combien coûte un client", "combien rapporte un prestataire". Use when
  the user asks to execute, audit, generate, prioritize, or improve work that clearly matches
  unit economics calculator, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `unit-economics-calculator` workflow or asks for a concrete NeedHelp deliverable in the `unit economics calculator` domain.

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

# Unit Economics Calculator — NeedHelp

## Quand utiliser ce skill

Pour calculer, modéliser et simuler les unit economics de la marketplace — la base de toute décision d'investissement growth.

## Dépendances

Charge `needhelp-brand-context` pour les données business.
Alimente `pricing-take-rate-modeler`, `weekly-growth-recap` (section rentabilité), `provider-recruiter` (ROI du recrutement supply).

## Instructions

### Input minimal

| Donnée | Exemple | Source |
|--------|---------|--------|
| Take rate moyen | 15% | Finance |
| AOV moyen (montant mission) | €180 | Data |
| Fréquence (transactions/client/an) | 2.5 | Data |
| Durée de vie client (mois) | 18 | Cohort analysis |
| Durée de vie prestataire (mois) | 24 | Cohort analysis |
| CAC demand (coût acquisition client) | €35 | Marketing |
| CAC supply (coût acquisition prestataire) | €80 | Marketing/Ops |
| Nb moyen de clients par prestataire actif | 8 | Data |
| Coût opérationnel par transaction | €5 | Ops |

### Calculs

```
## 💰 Unit Economics — NeedHelp — [Date]

### Revenu par transaction
Revenu brut NeedHelp = AOV × take rate = €[AOV] × [TR]% = €[rev]
Marge après coût ops = €[rev] - €[coût_ops] = €[marge_tx]

### LTV côté Demand (client)
LTV demand = marge/transaction × fréquence × durée de vie (années)
LTV demand = €[marge] × [freq] × [durée/12] = €[LTV_D]

### LTV côté Supply (prestataire)
LTV supply = LTV demand moyen × nb clients servis par prestataire
LTV supply = €[LTV_D] × [nb_clients] = €[LTV_S]

Note : la LTV supply est un multiple de la LTV demand — c'est pourquoi perdre un prestataire coûte beaucoup plus cher que perdre un client.

### CAC total (framework Two-Sided Marketplace)
CAC total = CAC demand + (CAC supply / nb clients par prestataire)
CAC total = €[CAC_D] + (€[CAC_S] / [N]) = €[CAC_T]

Interprétation : chaque client coûte €[CAC_D] directement + €[CAC_S/N] de supply mutualisé = €[CAC_T] total.

### Ratios clés
| Métrique | Valeur | Benchmark | Statut |
|----------|--------|-----------|--------|
| LTV:CAC demand | [X]:1 | ≥3:1 🟢 / 2-3:1 🟡 / <2:1 🔴 | 🟢🟡🔴 |
| LTV:CAC supply | [X]:1 | ≥3:1 🟢 | 🟢🟡🔴 |
| LTV:CAC total | [X]:1 | ≥3:1 🟢 | 🟢🟡🔴 |
| Payback demand | [X] mois | <12 🟢 / <6 🟢🟢 | 🟢🟡🔴 |
| Payback supply | [X] mois | <12 🟢 / <6 🟢🟢 | 🟢🟡🔴 |
| Contribution margin | [X]% | >50% 🟢 / 30-50% 🟡 | 🟢🟡🔴 |

### Par catégorie (si données disponibles)
| Catégorie | AOV | Freq/an | LTV demand | CAC D | LTV:CAC | Statut |
|-----------|-----|---------|-----------|-------|---------|--------|
| Plomberie | €X | X | €X | €X | X:1 | 🟢🟡🔴 |
| Ménage | €X | X | €X | €X | X:1 | 🟢🟡🔴 |
| Déménagement | €X | X | €X | €X | X:1 | 🟢🟡🔴 |
| [etc.] | | | | | | |

Observation : [ex: "Le ménage a la meilleure LTV grâce à la fréquence, malgré un AOV faible. Le déménagement a le meilleur AOV mais un LTV:CAC faible car fréquence quasi nulle."]
```

### Simulations d'impact

```
### 📊 Simulations

| Levier | Changement | Impact LTV:CAC | Impact revenu annuel |
|--------|-----------|----------------|---------------------|
| Rétention demand +20% | [X]m → [Y]m | [A]:1 → [B]:1 | +€[X] |
| Rétention supply +15% | [X]m → [Y]m | | +€[X] |
| Fréquence +1 tx/an | [X] → [Y] | [A]:1 → [B]:1 | +€[X] |
| CAC demand -20% | €[X] → €[Y] | [A]:1 → [B]:1 | - (même revenu, moins de coût) |
| Take rate +2pts | [X]% → [Y]% | [A]:1 → [B]:1 | +€[X] (si pas de churn supply) |
| AOV +10% | €[X] → €[Y] | [A]:1 → [B]:1 | +€[X] |

**Levier #1 le plus impactant** : [identifier lequel a le meilleur ratio effort/impact]
Typiquement : rétention > fréquence > CAC > take rate > AOV
```

### Règles

1. **Toujours calculer les deux côtés séparément** — supply et demand ont des economics très différents
2. **Le payback period est plus actionnable que le LTV:CAC** — il répond à "quand on récupère notre argent"
3. **La fréquence est souvent surestimée** en services à domicile — typiquement 1-3×/an hors ménage récurrent. Être conservateur
4. **Perdre un prestataire = perdre N clients** — la LTV supply est un multiple. Chaque € investi en rétention supply a un effet multiplicateur
5. **Le levier #1 est toujours la rétention** — +20% de rétention a plus d'impact que +2pts de take rate
6. **Attention au coût ops** — ne pas oublier le CS, les litiges, les remboursements dans le coût par transaction
7. **Benchmark LTV:CAC** : < 1:1 = perdre de l'argent, 1-2:1 = survivre, 3:1+ = sain, 5:1+ = sous-investissement en acquisition (accélérer)
8. **Ne pas comparer avec le SaaS** — les marketplaces de services ont des fréquences plus basses et des durées de vie plus courtes. Un LTV:CAC de 3:1 en marketplace est excellent

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `wiki/entities/market/needhelp.md` — CA 3.43M€, +263k prestataires, take rate 20-25%, AOV, fréquence, rétention pour initialiser tous les inputs du calcul
2. `wiki/concepts/growth/chantiers-strategiques-2026.md` — Stratégie d'investissement et leviers prioritaires pour contextualiser les simulations d'impact
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Données marketing actuelles (CAC demand/supply par canal) pour calculs précis

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger les ratios clés (LTV:CAC, payback period par segment), levier #1 identifié, et impact des 3 scénarios de simulation
- **Modèles complets dans** `raw/outputs/unit-economics/YYYY-MM-DD_unit-economics.md` — Le calcul complet avec tableaux et simulations pour tracking
