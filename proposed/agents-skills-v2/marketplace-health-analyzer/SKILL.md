---
name: marketplace-health-analyzer
description: >
  Diagnostic de santé de la marketplace NeedHelp — calcule et interprète les métriques
  fondamentales (fill rate, match rate, supply utilization, time-to-first-quote) globalement
  et par catégorie/ville. Déclencher quand l'utilisateur dit "analyse la santé marketplace",
  "fill rate", "liquidity", "supply demand ratio", "health check", "combien de demandes sans
  offre", "taux de conversion marketplace", "equilibre offre demande", "diagnostic
  marketplace", ou uploade un fichier de données de transactions. Use when the user asks to
  execute, audit, generate, prioritize, or improve work that clearly matches marketplace
  health analyzer, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social,
  Sanity, or orchestration workflows. Do not trigger for generic definitions, unrelated
  one-off questions, simple factual lookups, or when another more specific NeedHelp skill owns
  the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `marketplace-health-analyzer` workflow or asks for a concrete NeedHelp deliverable in the `marketplace health analyzer` domain.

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

# Marketplace Health Analyzer — NeedHelp

## Quand utiliser ce skill

Pour diagnostiquer la santé de la marketplace NeedHelp : est-ce que l'offre et la demande sont équilibrées ? Où sont les goulots d'étranglement ? Quelles zones ou catégories sont en tension ?

## Dépendances

Charge `needhelp-brand-context` pour les benchmarks internes et les catégories.
Alimente le `weekly-growth-recap` comme section dédiée.

## Instructions

### Mode 1 — Chiffres bruts (texte)

L'utilisateur donne les chiffres clés en texte. Minimum requis :
- Nombre total de demandes (période)
- Nombre de demandes ayant reçu au moins 1 devis
- Nombre de missions complétées
- Nombre de prestataires actifs

Calculer et afficher :

```
## 🏪 Diagnostic Marketplace — [Période]

### Métriques clés
| Métrique | Valeur | Benchmark | Statut |
|----------|--------|-----------|--------|
| **Fill rate** | X% | >60% = 🟢, 40-60% = 🟡, <40% = 🔴 | 🟢🟡🔴 |
| **Match rate** | X% | >70% = 🟢, 50-70% = 🟡, <50% = 🔴 | 🟢🟡🔴 |
| **Conversion rate** | X% | >30% = 🟢, 15-30% = 🟡, <15% = 🔴 | 🟢🟡🔴 |
| **Supply utilization** | X% | >50% = 🟢, 30-50% = 🟡, <30% = 🔴 | 🟢🟡🔴 |

### Définitions
- **Fill rate** = missions complétées / demandes totales
- **Match rate** = demandes avec ≥1 devis / demandes totales
- **Conversion rate** = missions complétées / demandes avec devis
- **Supply utilization** = missions / prestataires actifs
```

Ajouter un diagnostic en 3-5 phrases :
- Où est le principal goulot ? (pas assez de devis ? devis pas convertis ? pas assez de prestataires ?)
- Quelle est la tendance ? (amélioration / dégradation / stable)
- Quelle est la recommandation #1 ?

### Mode 2 — CSV détaillé

L'utilisateur uploade un CSV avec colonnes possibles :
- `date` : date de la demande
- `categorie` : catégorie de service
- `ville` ou `code_postal` : localisation
- `statut` : statut de la demande (nouvelle, devis_recu, acceptee, completee, annulee, expiree)
- `nb_devis` : nombre de devis reçus
- `temps_premier_devis` : temps en heures avant le premier devis
- `montant` : montant de la mission (si complétée)

Calculer toutes les métriques du Mode 1, PLUS :

**Par catégorie** (top 10) :
```
### 📊 Santé par catégorie
| Catégorie | Demandes | Fill rate | Match rate | TTQ médian | S/D ratio | Statut |
|-----------|----------|-----------|------------|------------|-----------|--------|
| Plomberie | XXX | XX% | XX% | Xh | X.X | 🟢🟡🔴 |
| Ménage | XXX | XX% | XX% | Xh | X.X | 🟢🟡🔴 |
| ... | | | | | | |
```

**Par zone géo** (top 10 villes) :
```
### 📍 Santé par zone
| Ville | Demandes | Fill rate | Nb pros actifs | S/D ratio | Statut |
|-------|----------|-----------|----------------|-----------|--------|
| Paris | XXX | XX% | XX | X.X | 🟢🟡🔴 |
| Lyon | XXX | XX% | XX | X.X | 🟢🟡🔴 |
| ... | | | | | |
```

**Time-to-first-quote** :
```
### ⏱️ Rapidité de réponse
| Métrique | Valeur | Benchmark |
|----------|--------|-----------|
| TTQ médiane | Xh | <2h = 🟢 |
| TTQ P90 | Xh | <24h = 🟢 |
| % réponse < 1h | X% | >30% = 🟢 |
| % réponse < 4h | X% | >60% = 🟢 |
```

**Supply/Demand ratio** :
- Ratio < 0.5 : 🔴 sous-approvisionnement critique — recruter d'urgence
- Ratio 0.5-1.0 : 🟡 tension — recruter activement
- Ratio 1.0-2.0 : 🟢 équilibré
- Ratio > 2.0 : 🟡 sur-approvisionnement — risque de churn supply (pas assez de demandes pour tous)
- Ratio > 3.0 : 🔴 sur-approvisionnement critique — les prestataires vont partir

### Étape finale — Recommandations priorisées

Toujours terminer par 3-5 recommandations actionnables classées par impact :

```
### ✅ Recommandations
1. 🔴 **[Action urgente]** — [Description précise + impact estimé]
   Ex: "Recruter 10 électriciens à Marseille — fill rate estimé passerait de 28% à ~45%"
2. 🟡 **[Action importante]** — [Description + impact]
3. 🟢 **[Optimisation]** — [Description + impact]
```

### Règles

1. **Ne JAMAIS inventer de chiffres** — si une donnée manque, écrire "[Non disponible]" et calculer avec ce qui est disponible
2. **Toujours comparer** — les chiffres bruts ne disent rien sans comparaison (vs semaine précédente, vs benchmark, vs autre catégorie)
3. **Prioriser par impact** — une catégorie avec 500 demandes et un fill rate de 30% est plus urgente qu'une catégorie avec 10 demandes et un fill rate de 20%
4. **Penser aux deux côtés** — un fill rate bas peut être dû à un manque de supply OU à des demandes de mauvaise qualité
5. **Seuils de benchmark** :
   - Fill rate : 🟢 >60% | 🟡 40-60% | 🔴 <40%
   - Match rate : 🟢 >70% | 🟡 50-70% | 🔴 <50%
   - TTQ médiane : 🟢 <2h | 🟡 2-6h | 🔴 >6h
   - Supply utilization : 🟢 >50% | 🟡 30-50% | 🔴 <30%
6. **Alerter automatiquement** si un indicateur passe en zone 🔴 — c'est une action requise, pas juste une observation
7. **Format condensé** — le diagnostic doit tenir sur 1 écran. Les détails par catégorie/ville sont en appendice

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Catégories de service, benchmarks internes de fill rate/match rate par catégorie
2. `wiki/entities/market/needhelp.md` — Contexte marketplace (CA, nombre de prestataires actifs, supply/demand global)
3. `wiki/concepts/marketplace/mise-en-relation-qualifiee.md` — Stratégie de matching et priorités qualité
4. `wiki/index.md` — Accès au catalogue wiki pour contextualiser les diagnostics passés

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le diagnostic complet (métriques clés, goulot d'étranglement principal, recommandations priorisées #1-3, impacts estimés sur le GMV/fill rate)
