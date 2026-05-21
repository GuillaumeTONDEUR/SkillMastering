---
name: cohort-analyzer
description: >
  Interprète les données de cohortes NeedHelp et identifie les patterns de rétention critiques
  — séparément côté client (demand) et prestataire (supply). Déclencher quand l'utilisateur
  dit "analyse de cohortes", "rétention par cohorte", "courbe de rétention", "magic number",
  "rétention supply", "rétention demand", "analyse cohorte", "retention curve", "qui reste",
  "qui part", "taux de rétention", ou uploade un tableau de rétention. Use when the user asks
  to execute, audit, generate, prioritize, or improve work that clearly matches cohort
  analyzer, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `cohort-analyzer` workflow or asks for a concrete NeedHelp deliverable in the `cohort analyzer` domain.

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

# Cohort Analyzer — NeedHelp

## Quand utiliser ce skill

Pour interpréter les tableaux de rétention par cohorte, identifier les patterns critiques, et recommander des actions d'amélioration.

## Dépendances

Charge `needhelp-brand-context` pour les benchmarks.
Alimente `weekly-growth-recap`, `experiment-designer`, `churn-reactivation-strategist`.

## Instructions

### Input

**Format tableau** : lignes = mois d'inscription, colonnes = M0-M12, valeurs = % actifs.
**Format CSV** : user_id, date_inscription, date_dernière_activité, nb_transactions, catégorie, type (client/prestataire).

**Critique** : toujours demander si demand ou supply. Ne JAMAIS mélanger.

### Analyse complète

```
## 📈 Analyse de cohortes — [Client/Prestataire] — [Période]

### Vue d'ensemble
| Métrique | Valeur | Benchmark | Statut |
|----------|--------|-----------|--------|
| Rétention médiane M1 | X% | Client >50%, Presta >70% | 🟢🟡🔴 |
| Rétention médiane M3 | X% | Client >35%, Presta >55% | 🟢🟡🔴 |
| Rétention médiane M6 | X% | Client >25%, Presta >45% | 🟢🟡🔴 |
| Rétention médiane M12 | X% | Client >15%, Presta >35% | 🟢🟡🔴 |
| Point de stabilisation | M[X] | - | - |
| Tendance inter-cohortes | ↑↓→ | Amélioration = 🟢 | 🟢🟡🔴 |

### Décomposition du drop principal
Le plus gros drop se produit entre M[X] et M[X+1] : -X points.
Interprétation : [ex: "les clients sans 2ème besoin dans les 2 mois ne reviennent jamais"]

### Cohortes remarquables
**🟢 Meilleure : [Mois]** — M6 à X%
Hypothèses : [feature lancée ? campagne qualitative ? saison favorable ? meilleur fill rate ?]

**🔴 Pire : [Mois]** — M6 à X%
Hypothèses : [bug ? source d'acquisition bas de gamme ? fill rate bas ? période creuse supply ?]

### Magic Number

Comportements early à tester (spécifiques NeedHelp) :
| Comportement | Corrélation attendue |
|-------------|---------------------|
| Temps inscription → 1er job | Plus court = meilleur |
| Nb devis reçus/envoyés dans 7j | Plus = meilleure expérience |
| Note 1ère mission (client) | 4+ ★ = forte rétention |
| Paiement reçu dans 7j (prestataire) | Le plus fort prédicteur supply |
| 2ème transaction dans 30j | Seuil d'habitude |

Format résultat :
"Les [type] qui [comportement] dans les [Y] premiers jours ont [Z]× plus de rétention M6."

Exemple : "Les prestataires payés dans les 7 jours : 62% de rétention M6 vs 19% pour les autres (3.3×)."

### GMV Retention (avancé)

Si données de montant disponibles :
- GMV retention > user retention = expansion (fidèles dépensent plus → 🟢)
- GMV retention < user retention = contraction (fidèles dépensent moins → 🔴)
- Benchmark a16z : meilleures marketplaces > 100% GMV retention M12

### Segmentation par catégorie

| Catégorie | Rétention M6 | Attendu | Écart | Action |
|-----------|-------------|---------|-------|--------|
| Ménage (récurrent) | X% | >40% | | Si bas → désintermédiation probable |
| Plomberie (ponctuel) | X% | >15% | | Normal si bas — besoin ponctuel |
| Jardinage (saisonnier) | X% | >25% | | Ajuster pour saisonnalité |

### ✅ Recommandations
1. **Accélérer le magic number** : [action — ex: "pousser les 1ères demandes dans l'heure post-inscription"] → chaîner email-lifecycle-builder
2. **Investiguer cohorte [X]** : croiser avec données produit/ops du mois
3. **Réduire le drop M0→M1** : séquence d'onboarding intensive 48h → chaîner provider-onboarding-optimizer
4. **Segmenter** : si catégories récurrentes ont rétention basse → chaîner anti-disintermediation-monitor
```

### Règles

1. **TOUJOURS séparer supply et demand** — les mélanger produit du bruit
2. **Le point de stabilisation > le taux absolu** — courbe qui se stabilise à 25% > courbe à 35% M3 qui continue de baisser
3. **Corréler avec les événements** — chaque cohorte vit dans un contexte (feature, bug, campagne, saison)
4. **< 100 utilisateurs par cohorte = bruit** — le mentionner explicitement
5. **La rétention se joue dans les 14 premiers jours** — c'est là que le magic number opère
6. **Benchmarks marketplace services** : Demand M6 ~30% = bon, Supply M6 ~45% = bon (Lenny Rachitsky / Casey Winters)
7. **Tendances sur 3-6 cohortes** plus fiables qu'une anomalie ponctuelle

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `wiki/concepts/marketplace/mise-en-relation-qualifiee.md` — Comprendre les dynamiques supply/demand de NeedHelp pour interpreter les patterns de rétention
2. `wiki/entities/market/needhelp.md` — Benchmarks de rétention par segment (client/prestataire), CA et volume pour contextualiser les chiffres
3. `wiki/index.md` — Identifier les pages de CRM et onboarding qui pourraient expliquer des inflexions de cohortes

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger les cohortes analysées (période, segment), points critiques (drop principal, magic number trouvé), et recommandations d'action
- **Analyses complètes dans** `raw/outputs/cohort-analysis/YYYY-MM-DD_cohort-analysis_[segment].md` — L'analyse détaillée avec tableaux, benchmarks et pistes de levier
