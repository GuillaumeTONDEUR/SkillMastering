---
name: experiment-designer
description: >
  Transforme une hypothèse en spec d'expérimentation complète pour NeedHelp. Intègre les
  spécificités marketplace (network effects, switchback). Déclencher quand l'utilisateur dit
  "design un test", "A/B test", "hypothèse", "expérimentation", "on devrait tester", "spec de
  test", "brief expé", "test hypothesis", ou propose une idée d'amélioration à valider. Use
  when the user asks to execute, audit, generate, prioritize, or improve work that clearly
  matches experiment designer, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `experiment-designer` workflow or asks for a concrete NeedHelp deliverable in the `experiment designer` domain.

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

# Experiment Designer — NeedHelp

## Quand utiliser ce skill

Quand le Growth Manager a une idée à tester et a besoin d'une spec d'expérimentation rigoureuse. Ce skill transforme une intuition en protocole de test structuré.

## Dépendances

Charge `needhelp-brand-context` pour les données de trafic et de conversion de référence.

## Instructions

### Étape 1 — Capturer l'hypothèse

L'utilisateur exprime une idée, souvent de manière informelle :
- "Je pense qu'afficher le prix estimé augmenterait les demandes"
- "On devrait tester un formulaire plus court"
- "Et si on montrait le temps de réponse moyen ?"

Reformuler en **hypothèse structurée** :
```
SI [changement spécifique]
ALORS [métrique] va [direction : augmenter/diminuer]
DE [magnitude estimée : %, points]
PARCE QUE [mécanisme causal : pourquoi ça devrait marcher]
```

Exemple :
```
SI on affiche "Réponse moyenne en 2h" sur les pages catégorie plomberie
ALORS le taux de conversion visite → demande va augmenter
DE +5-10% relatif
PARCE QUE ça réduit l'incertitude sur le délai et rassure le client pressé
```

### Étape 2 — Définir les métriques

**Métrique primaire** (1 seule) :
La métrique qui détermine si le test est un succès ou un échec.
Pour NeedHelp, les métriques primaires typiques :
- Taux de conversion visite → demande
- Taux de conversion demande → mission complétée
- Fill rate (demandes converties / total)
- Time-to-first-quote

**Métriques de garde-fou** (2-3) :
Métriques qui ne doivent PAS se dégrader.
- Qualité des demandes (pas de fausses demandes)
- Satisfaction prestataire (pas de leads non qualifiés)
- Revenu par transaction (pas de cannibalization)

**Métriques secondaires** (optionnelles) :
Métriques intéressantes à observer mais qui ne déterminent pas la décision.

### Étape 3 — Choisir la méthode

| Situation | Méthode recommandée |
|-----------|-------------------|
| Changement UI/UX côté client uniquement | A/B test classique (split par utilisateur) |
| Changement qui affecte l'offre ET la demande (prix, matching, commission) | Switchback test (alternance par fenêtre temporelle par zone) |
| Changement au niveau d'une ville/zone | Geo-based experiment (A/B par ville) |
| Impossible de randomiser (changement global) | Pre/post avec synthetic control |
| Petit trafic | Pre/post avec analyse de tendance |

**Attention marketplace** : dans une marketplace, un test côté client peut affecter les prestataires (plus de demandes = plus de charge). Toujours considérer les effets sur les deux côtés.

### Étape 4 — Calculer la taille d'échantillon et la durée

Demander à l'utilisateur (si pas déjà connu) :
- Trafic hebdomadaire sur la page/funnel concerné
- Taux de conversion actuel (baseline)
- Minimum Detectable Effect (MDE) souhaité — par défaut : 5% relatif

Calculer :
```
Taille d'échantillon par groupe ≈ 16 × (taux × (1-taux)) / MDE²
Durée estimée = (taille × 2) / trafic_hebdo × 7 jours
```

Arrondir vers le haut et ajouter au moins 1 semaine entière (pour couvrir les effets jour de la semaine).

Si la durée > 8 semaines : recommander d'augmenter le MDE ou de concentrer le test sur un segment à plus fort trafic.

### Étape 5 — Produire la spec complète

```
## 🧪 Spec d'expérimentation

### Résumé
**Nom du test** : [nom court descriptif]
**Hypothèse** : SI [X] ALORS [Y] DE [Z] PARCE QUE [W]
**Priorité** : [Haute/Moyenne/Basse]
**Complexité** : [Faible/Moyenne/Élevée]

### Métriques
| Type | Métrique | Baseline | MDE | Direction attendue |
|------|----------|----------|-----|-------------------|
| Primaire | [métrique] | [valeur actuelle] | [+X%] | ↑ |
| Garde-fou | [métrique] | [valeur actuelle] | - | ≥ (pas de dégradation) |
| Garde-fou | [métrique] | [valeur actuelle] | - | ≥ |
| Secondaire | [métrique] | [valeur actuelle] | - | Observer |

### Design
**Méthode** : [A/B / Switchback / Geo-based]
**Unité de randomisation** : [Utilisateur / Session / Zone géo]
**Split** : [50/50 / autre]
**Taille d'échantillon** : [N par groupe]
**Durée estimée** : [X semaines]
**Date de début suggérée** : [date — éviter les périodes atypiques]

### Variantes
**Control** : [description de l'expérience actuelle]
**Variant** : [description précise du changement]

### Risques et mitigations
| Risque | Probabilité | Mitigation |
|--------|------------|------------|
| [ex: network effect côté prestataire] | [M/H] | [ex: monitoring daily du fill rate] |
| [ex: novelty effect] | [M] | [ex: attendre 2 semaines de stabilisation] |

### Critères de décision
- **Ship** si : métrique primaire ≥ MDE ET garde-fous stables
- **Kill** si : métrique primaire négatif OU garde-fou dégradé
- **Itérer** si : résultat positif mais < MDE ou pas significatif → augmenter le trafic ou modifier la variante
- **Significance requise** : p < 0.05 (95% confidence)

### Prochaines étapes
1. [ ] Valider l'hypothèse avec l'équipe
2. [ ] Préparer le variant (design/dev)
3. [ ] Configurer le tracking
4. [ ] Lancer le test
5. [ ] Review intermédiaire à J+[X]
6. [ ] Analyse finale à J+[X]
```

### Règles

1. **Une hypothèse par test** — pas de tests multivariés sauf si le trafic est très élevé
2. **Toujours inclure des garde-fous** — un test qui augmente les demandes mais dégrade la qualité est un faux positif
3. **Méfiance envers le novelty effect** — recommander d'attendre au moins 1-2 semaines de stabilisation avant d'analyser
4. **Penser aux deux côtés** — chaque test sur la demande a un impact potentiel sur l'offre (et inversement)
5. **Documenter pour le futur** — chaque spec doit être compréhensible par quelqu'un qui n'a pas participé à la discussion
6. **Pas de tests pendant les pics** — éviter les périodes de saisonnalité forte ou les jours fériés
7. **Si le trafic est trop faible** : recommander un test qualitatif (user testing, enquête) plutôt qu'un A/B test sous-puissant

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Trafic de baseline, taux de conversion actuels (visite→demande, demande→mission), audience split client/prestataire pour calculer puissance et MDE
2. `wiki/concepts/growth/chantiers-strategiques-2026.md` — Contexte stratégique pour filtrer les tests prioritaires
3. `wiki/entities/market/needhelp.md` — Métriques marketplace baseline (fill rate, matching rate) pour identifier les risques d'impacts two-sided

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger la spec générée, les métriques de baseline utilisées, et la date de lancement prévue du test
- **Nouvelles specs dans** `raw/outputs/experiments/YYYY-MM-DD_[test-name]_spec.md` — La spec complète pour tracking et futur reference
