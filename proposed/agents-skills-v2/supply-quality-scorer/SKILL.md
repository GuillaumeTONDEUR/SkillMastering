---
name: supply-quality-scorer
description: >
  Score composite de qualité des prestataires NeedHelp pour identifier ceux à promouvoir,
  accompagner ou surveiller. Déclencher quand l'utilisateur dit "score qualité prestataires",
  "ranking pros", "quality score supply", "prestataires à risque", "top prestataires",
  "classement prestataires", "quality assessment", "évaluation prestataires", "qui sont nos
  meilleurs pros", "prestataires en difficulté". Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches supply quality scorer, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `supply-quality-scorer` workflow or asks for a concrete NeedHelp deliverable in the `supply quality scorer` domain.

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

# Supply Quality Scorer — NeedHelp

## Quand utiliser ce skill

Pour évaluer, segmenter et actionner la base de prestataires NeedHelp par niveau de qualité.

## Dépendances

Charge `needhelp-brand-context`. Alimente `churn-reactivation-strategist` (segment à risque), `provider-recruiter` (remplacement des perdus), `weekly-growth-recap` (section supply health).

## Instructions

### Input

CSV ou données avec colonnes possibles :
- `prestataire_id`, `nom`, `categorie`, `ville`
- `note_moyenne` (sur 5), `nb_avis`
- `taux_completion` (missions complétées / missions acceptées)
- `temps_reponse_median` (en heures)
- `nb_missions_total`, `nb_missions_30j`
- `anciennete` (en mois)
- `taux_annulation`
- `dernier_login` ou `derniere_activite`

### Scoring composite sur 100

| Critère | Poids | Calcul | Logique NeedHelp |
|---------|-------|--------|------------------|
| Note moyenne | 30% | (note / 5) × 30 | La satisfaction client est la métrique #1 |
| Taux de complétion | 25% | taux × 25 | Un prestataire qui annule détruit la confiance |
| Réactivité | 20% | (1 - min(temps_réponse, 24) / 24) × 20 | 78% des clients choisissent le 1er répondant |
| Volume d'activité | 15% | min(nb_missions_30j / 10, 1) × 15 | Un prestataire actif est un prestataire retenu |
| Fiabilité | 10% | (1 - taux_annulation) × 10 | Annulations = perte de GMV et de confiance |

**Bonus** (ajoutés au score, plafond 100) :
- Ancienneté > 12 mois : +3 points
- Nb avis > 20 : +2 points
- Profil complété à 100% (photo, bio, portfolio) : +2 points

**Malus** :
- Inactif > 14 jours : -5 points
- Taux d'annulation > 20% : -10 points
- Note < 3.5 : -10 points

### Segmentation et actions

| Segment | Score | Volume type | Action immédiate |
|---------|-------|------------|------------------|
| 🥇 **Gold** | 80-100 | ~10-15% | Badge "Top Pro NeedHelp", priorité matching, solliciter pour témoignage/parrainage, email de reconnaissance |
| 🥈 **Silver** | 60-79 | ~30-40% | Tips personnalisés pour monter en Gold, accès à des demandes premium, encouragement |
| 🥉 **Bronze** | 40-59 | ~25-35% | Coaching : "Améliorer votre taux de réponse de Xh à Yh vous donnerait +Z% de missions", tutoriels |
| ⚠️ **À risque** | 20-39 | ~10-15% | Contact CS proactif, comprendre les freins, plan d'amélioration sur 30j. Déclencher `churn-reactivation-strategist` |
| 🔴 **Critique** | <20 | ~5% | Review manuelle. Si pas d'amélioration après 2 relances → suspension temporaire avec message clair |

### Output

```
## 🏆 Quality Score — Prestataires NeedHelp — [Date]

### Distribution globale
| Segment | Nb | % | Évolution vs mois préc. |
|---------|----|---|------------------------|
| 🥇 Gold | X | X% | +X / -X |
| 🥈 Silver | X | X% | +X / -X |
| 🥉 Bronze | X | X% | +X / -X |
| ⚠️ À risque | X | X% | +X / -X |
| 🔴 Critique | X | X% | +X / -X |

### Distribution par catégorie
| Catégorie | Gold% | Silver% | Bronze% | Risque% | Score moyen |
|-----------|-------|---------|---------|---------|-------------|
| Plomberie | X% | X% | X% | X% | XX/100 |
| Ménage | X% | X% | X% | X% | XX/100 |
| [etc.] | | | | | |

### 🚨 Alertes
- [X] prestataires passés de Silver → À risque (churn imminent)
- [X] Gold inactifs > 14j (réactivation prioritaire — ce sont les meilleurs)
- Catégorie [X] : score moyen en baisse de X points → investiguer

### 🌟 Top 5 du mois
| Rang | Prestataire | Catégorie | Ville | Score | Missions 30j | Note |
|------|-------------|-----------|-------|-------|-------------|------|
| 1 | [nom] | [cat] | [ville] | XX | X | X.X★ |

### 📋 Actions prioritaires
1. **Gold** : envoyer email de reconnaissance cette semaine + proposer programme ambassadeur
2. **À risque ([X] prestataires)** : déclencher séquence de réengagement → `churn-reactivation-strategist`
3. **Critique ([X] prestataires)** : review CS manuelle d'ici vendredi
4. **Catégorie [X] en baisse** : investiguer la cause (trop de demandes ? demandes mal qualifiées ? concurrence ?)
```

### Règles

1. **Le scoring est un outil, pas un jugement** — un prestataire Bronze n'est pas "mauvais", il a besoin d'accompagnement
2. **Les Gold sont le trésor** — leur départ est la pire chose qui puisse arriver. Les monitorer spécialement
3. **Contextualiser par catégorie** — un plombier avec 15 missions/mois et un jardinier avec 3 sont tous deux performants. Le volume attendu varie
4. **L'inactivité est le signal #1 de churn** — un prestataire qui se déconnecte est plus urgent qu'un prestataire avec une note moyenne
5. **Ne pas automatiser la suspension** — la décision de suspendre un prestataire doit toujours passer par un humain. Le skill recommande, ne décide pas
6. **Feedback loop** — les prestataires doivent connaître leur score et savoir comment l'améliorer. La transparence crée la motivation
7. **Adapter les poids** — si NeedHelp a des données montrant qu'un critère est plus prédictif du succès, ajuster les poids en conséquence

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Catégories de service, personas supply-side, volumes d'activité attendus par métier
2. `wiki/entities/market/needhelp.md` — Contexte marketplace (nombre de prestataires actifs, distribution par catégorie)
3. `wiki/concepts/marketplace/mise-en-relation-qualifiee.md` — Critères de qualité supply et standards NeedHelp
4. `wiki/index.md` — Accès au catalogue wiki pour contextualiser les analyses de supply précédentes

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger la distribution des segments (Gold/Silver/Bronze/Risque/Critique %), les alertes soulevées (inactifs, churn imminent, baisses par catégorie), les top 5 du mois, et les actions prioritaires (reconnaissance Gold, réengagement Risque, revue CS Critique)
