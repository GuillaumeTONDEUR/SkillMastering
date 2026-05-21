---
name: pricing-take-rate-modeler
description: >
  Modélise l'impact d'un changement de pricing ou de take rate sur la marketplace NeedHelp.
  Déclencher quand l'utilisateur dit "changement de pricing", "take rate", "impact
  commission", "simulation prix", "modifier la commission", "pricing strategy", "élasticité
  prix", "what if pricing", "commission variable", "baisser la commission", "augmenter la
  commission", "combien on gagne par transaction". Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches pricing take rate modeler,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `pricing-take-rate-modeler` workflow or asks for a concrete NeedHelp deliverable in the `pricing take rate modeler` domain.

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

# Pricing Take Rate Modeler — NeedHelp

## Quand utiliser ce skill

Pour simuler l'impact d'un changement de pricing sur le revenu, le GMV, et la rétention des deux côtés de la marketplace.

## Dépendances

Charge `needhelp-brand-context` pour le take rate actuel et les données de GMV.
Alimente `anti-disintermediation-monitor` (impact sur le leakage), `unit-economics-calculator` (impact sur les unit economics).

## Instructions

### Input

| Donnée | Requis | Exemple |
|--------|--------|---------|
| Take rate actuel | ✅ | 15% |
| GMV mensuel | ✅ | €500 000 |
| Nb transactions/mois | ✅ | 3 000 |
| Nb prestataires actifs | ✅ | 800 |
| Rétention supply actuelle M6 | 🟡 Souhaité | 55% |
| Churn rate supply mensuel | 🟡 Souhaité | 5% |
| Élasticité estimée | ❌ Optionnel | Le skill propose 3 scénarios |

### Modélisation

```
## 💲 Simulation Pricing — NeedHelp

### Situation actuelle
| Métrique | Valeur |
|----------|--------|
| Take rate | X% |
| GMV mensuel | €X |
| Revenu NeedHelp (GMV × take rate) | €X |
| AOV moyen | €X |
| Transactions/mois | X |
| Prestataires actifs | X |
| Revenu moyen par prestataire | €X/mois |

### Impact d'un changement de take rate

**Hypothèses d'élasticité** :
- Conservateur : chaque +1pt de take rate → -2% de GMV (prestataires partent / désintermédiation)
- Modéré : chaque +1pt → -4% de GMV
- Agressif : chaque +1pt → -7% de GMV

| Scénario | Take rate | Élasticité | GMV estimé | Revenu NeedHelp | Delta revenu | Risque supply |
|----------|-----------|-----------|-----------|----------------|-------------|---------------|
| Actuel | X% | - | €X | €X | - | - |
| +2pts conservateur | X% | -2%/pt | €X | €X | +€X (+X%) | 🟡 |
| +2pts modéré | X% | -4%/pt | €X | €X | +€X (+X%) | 🟡 |
| +2pts agressif | X% | -7%/pt | €X | €X | +/-€X | 🔴 |
| +5pts conservateur | X% | -2%/pt | €X | €X | +€X (+X%) | 🟡 |
| +5pts modéré | X% | -4%/pt | €X | €X | +/-€X | 🔴 |
| +5pts agressif | X% | -7%/pt | €X | €X | -€X | 🔴🔴 |
| -2pts (baisse) | X% | +3%/pt | €X | €X | +/-€X | 🟢 |
| -5pts (baisse) | X% | +3%/pt | €X | €X | -€X | 🟢 |

### Modèles de pricing alternatifs

| Modèle | Description | Avantages | Risques | Adapté NeedHelp ? |
|--------|-------------|-----------|---------|-------------------|
| **Fixe uniforme** | X% sur tout | Simple à comprendre | Pas optimisé par catégorie | Actuel |
| **Variable par catégorie** | Ménage 12%, plomberie 18%, déménagement 20% | Adapté à l'élasticité par catégorie | Complexité, perception d'injustice | 🟢 Recommandé |
| **Dégressif volume** | 20% première mission, 15% suivantes, 10% après 5 | Anti-désintermédiation | Revenu par transaction en baisse | 🟢 Recommandé pour récurrent |
| **Dégressif ancienneté** | Commission qui baisse avec l'ancienneté du prestataire | Rétention supply | Revenu en baisse sur les top prestataires | 🟡 À évaluer |
| **Abonnement + commission basse** | €29/mois + 8% vs 0 + 18% | Revenu prévisible, faible commission perçue | Barrière à l'entrée supply | 🟡 Hybride intéressant |
| **Côté client** | Commission payée par le client (comme Airbnb) | Prestataire ne "voit" pas la commission | Le client compare avec le prix direct | 🟡 Changement structurel |

### Pricing variable par catégorie (recommandé)

| Catégorie | Take rate suggéré | Logique |
|-----------|------------------|---------|
| Ménage | 10-12% | Récurrent, risque leakage élevé → commission basse pour retenir sur plateforme |
| Jardinage | 12-15% | Semi-récurrent, même logique |
| Plomberie | 15-20% | Ponctuel, urgence, le client ne va pas contourner pour une urgence |
| Serrurerie | 18-22% | Très ponctuel, urgence maximale, willingness to pay élevée |
| Déménagement | 15-18% | Ponctuel, ticket élevé, faible risque de leakage |
| Peinture | 15-18% | Ponctuel, projet planifié |
| Bricolage | 12-15% | Mixte récurrent/ponctuel |

### Benchmarks concurrents
| Acteur | Take rate | Modèle |
|--------|-----------|--------|
| TaskRabbit | 15% (client-side) | Commission client |
| Thumbtack | ~15-20% (lead cost) | Pay-per-lead |
| Fiverr | 20% (seller) + 5.5% (buyer) | Double commission |
| Uber | 25-30% | Commission prestataire |
| Airbnb | 3% (host) + 14% (guest) | Split commission |

### ⚠️ Points de vigilance
- **"A rake too far" (Bill Gurley)** : un take rate trop élevé invite la concurrence et la désintermédiation
- **Effet signal** : une hausse de commission est un signal négatif fort côté supply — communiquer proactivement
- **Test avant déploiement** : toujours recommander un geo-test ou un test par cohorte plutôt qu'un changement global

### 🎯 Recommandation
[1 recommandation claire avec justification et scénario de déploiement]
```

### Règles

1. **Toujours modéliser 3 scénarios** (conservateur/modéré/agressif) — l'élasticité est incertaine
2. **Le revenu ≠ la bonne métrique seule** — un take rate plus élevé qui fait partir 30% des prestataires est une perte nette
3. **Penser au signal** — la communication autour du changement est aussi importante que le chiffre lui-même
4. **Tester avant de déployer** — geo-test ou A/B par cohorte, jamais de changement global sans validation
5. **Différencier par récurrence** — les catégories récurrentes nécessitent un take rate plus bas pour éviter le leakage
6. **Le take rate optimal maximise le revenu × la rétention**, pas le revenu seul
7. **Comparer aux concurrents** — si NeedHelp est significativement au-dessus du marché, c'est un signal d'alerte

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `wiki/entities/market/needhelp.md` — Take rate actuel (20-25%), GMV mensuel, transactions/mois, nb prestataires actifs, rétention M6 pour initialiser le modèle
2. `wiki/entities/competitors/` — Pricing des concurrents (TaskRabbit, Thumbtack, Fiverr, Uber, Airbnb) pour benchmark et élasticité comparative
3. `wiki/concepts/marketplace/mise-en-relation-qualifiee.md` — Récurrence par catégorie et risques de désintermédiation pour adapter l'élasticité par segment
4. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Distribution des transactions par catégorie et données de churn pour modèle catégorie

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger les 3 scénarios (conservateur/modéré/agressif), impact revenu/GMV/churn estimé, et recommandation de test vs déploiement
- **Modèles complets dans** `raw/outputs/pricing/YYYY-MM-DD_pricing-simulation_[scenario].md` — Les 3 scénarios détaillés avec tableaux et alertes de risque
