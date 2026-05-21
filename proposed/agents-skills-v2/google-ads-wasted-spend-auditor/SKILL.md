---
name: google-ads-wasted-spend-auditor
description: >
  Identifie le budget Google Ads gaspillé sur des termes de recherche non pertinents pour
  NeedHelp. Complémentaire au negative-kw-analyzer existant avec un angle purement financier.
  Déclencher quand l'utilisateur dit "audit dépenses", "wasted spend", "budget gaspillé",
  "termes de recherche inutiles", "audit search terms", "combien on perd", "dépenses inutiles
  ads", ou uploade un search terms report. Use when the user asks to execute, audit, generate,
  prioritize, or improve work that clearly matches google ads wasted spend auditor, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `google-ads-wasted-spend-auditor` workflow or asks for a concrete NeedHelp deliverable in the `google ads wasted spend auditor` domain.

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

# Google Ads Wasted Spend Auditor — NeedHelp

## Quand utiliser ce skill

Pour identifier combien de budget Google Ads est dépensé sur des requêtes non pertinentes et récupérer ce budget pour des requêtes qui convertissent.

## Dépendances

Complémentaire au `negative-kw-analyzer` existant (qui fait l'analyse stratégique des mots-clés). Ce skill se concentre sur l'impact financier.
Peut chaîner vers `ad-creative-refresher` pour réinvestir le budget récupéré.

## Instructions

### Input

CSV du search terms report Google Ads avec au minimum :
- `search_term` : le terme de recherche
- `cost` : coût en €
- `clicks` : nombre de clics
- `conversions` : nombre de conversions
- `impressions` : impressions (optionnel)

Colonnes optionnelles utiles : `campaign`, `ad_group`, `ctr`, `cpa`, `conversion_rate`

### Analyse

#### Étape 1 — Catégorisation par pattern

Regrouper les termes NON par mot-clé individuel mais par **famille/pattern** :

| Pattern | Exemples | Intention | Action |
|---------|----------|-----------|--------|
| Emploi/recrutement | "emploi plombier", "offre emploi électricien", "salaire peintre" | Cherche un job, pas un service | ❌ Exclure |
| Formation | "formation plomberie", "devenir électricien", "CAP peintre" | Veut se former | ❌ Exclure |
| DIY/tutoriel | "comment réparer fuite", "tuto peinture", "changer prise soi même" | Veut faire seul | ❌ Exclure |
| Marque concurrente | "frizbiz plombier", "yoojo ménage" | Cherche un concurrent | ⚠️ Évaluer |
| Géo hors zone | termes avec des villes non couvertes | Hors zone de service | ❌ Exclure |
| Commercial/B2B | "plombier professionnel devis entreprise", "contrat entretien" | Client B2B | ⚠️ Évaluer |
| Non qualifié | "plombier gratuit", "ménage pas cher" | Low intent / mauvais match | ⚠️ Évaluer |

#### Étape 2 — Calcul du gaspillage

```
## 💸 Audit Wasted Spend — [Période]

### Résumé financier
| Métrique | Valeur |
|----------|--------|
| Dépense totale analysée | €X |
| Dépense sur termes non pertinents | €X |
| **% de budget gaspillé** | **X%** |
| Budget récupérable/mois | **€X** |
| Conversions perdues estimées (si réinvesti) | ~X |

### Détail par pattern
| Pattern | Nb termes | Coût total | Clics | Conv. | Action |
|---------|-----------|-----------|-------|-------|--------|
| Emploi/recrutement | X | €X | X | 0 | ❌ Exclure (phrase) |
| Formation | X | €X | X | 0 | ❌ Exclure (phrase) |
| DIY/tutoriel | X | €X | X | X | ❌ Exclure (phrase) |
| Géo hors zone | X | €X | X | 0 | ❌ Exclure (exact) |
| [Autres patterns] | X | €X | X | X | ⚠️ Évaluer |

### Top 10 termes les plus coûteux sans conversion
| Terme | Coût | Clics | Conv. | Pattern |
|-------|------|-------|-------|---------|
| [terme] | €X | X | 0 | [pattern] |
| ... | | | | |

### Négatives recommandées
**À ajouter immédiatement (phrase match)** :
- "emploi" / "recrutement" / "offre emploi"
- "formation" / "devenir" / "CAP" / "diplôme"
- "comment" / "tuto" / "soi même" / "DIY"
- [termes géo hors zone]

**À évaluer avant exclusion** :
- [termes avec quelques conversions mais CPA élevé]
```

#### Étape 3 — Recommandations de réallocation

```
### 💡 Réallocation suggérée
Le budget récupéré (€X/mois) peut être réinvesti dans :
1. **[Campagne/catégorie performante]** — CPA actuel €X, +€X de budget → ~X conversions additionnelles estimées
2. **[Nouvelle campagne à tester]** — justification
3. **[Augmentation des enchères sur les top performers]** — termes avec bon taux de conversion mais position moyenne > 3
```

### Règles

1. **Grouper par pattern, pas par terme** — 50 termes "emploi X" = 1 recommandation, pas 50
2. **Quantifier en euros** — chaque recommandation doit avoir un impact € estimé
3. **Distinguer "exclure" vs "évaluer"** — un terme avec 1-2 conversions mais un CPA 3× la moyenne n'est pas forcément à exclure immédiatement
4. **Type de correspondance** — recommander phrase match pour les patterns larges, exact match pour les termes spécifiques
5. **Ne pas sur-exclure** — un audit trop agressif peut réduire le volume. Viser un sweet spot de 10-20% de budget récupéré

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `projects/adele-ads/data/daily/` — Extraire le search terms report CSV pour l'analyse de gaspillage (sync Drive `1Zi39v-NVKNCNrheIpDiP9yP2BbnGMJLy`)
2. `projects/adele-ads/campaigns/` — Consulter les structures de campagnes NeedHelp pour contextualiser les termes non pertinents par catégorie
3. `wiki/concepts/ads/quality-score-strategy.md` — Comprendre les critères NeedHelp de pertinence pour calibrer l'exclusion
4. `wiki/entities/tools/google-ads.md` — Référence des paramètres Google Ads NeedHelp

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le montant de budget gaspillé identifié en euros et pourcentage, les patterns exclus (avec count de termes), budget récupérable estimé, et récommandations de réallocation par canal
- **Optionnel** : si audit révèle un pattern de gaspillage récurrent → documenter dans `wiki/synthesis/ads-budget-efficiency-audit.md`
