---
name: ab-test-results-interpreter
description: >
  Interprète les résultats bruts d'un A/B test et recommande une décision. Déclencher quand
  l'utilisateur dit "résultats du test", "interprète le A/B test", "significance statistique",
  "on ship ou pas", "analyse du test", "résultats expé", "le test est fini", ou fournit des
  données control vs variant. Use when the user asks to execute, audit, generate, prioritize,
  or improve work that clearly matches ab test results interpreter, especially NeedHelp
  growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not
  trigger for generic definitions, unrelated one-off questions, simple factual lookups, or
  when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `ab-test-results-interpreter` workflow or asks for a concrete NeedHelp deliverable in the `ab test results interpreter` domain.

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

# A/B Test Results Interpreter — NeedHelp

## Quand utiliser ce skill

Quand un A/B test est terminé et qu'il faut décider : ship, kill, ou continuer.

## Dépendances

Charge `needhelp-brand-context` pour les taux de conversion de référence et le trafic NeedHelp.
Alimenté par `experiment-designer` (specs des tests). Alimente `weekly-growth-recap` (section expérimentation).

## Instructions

### Input

Au minimum : control (N, conversions) et variant (N, conversions).
Optionnel : métriques secondaires, segmentation, durée du test, métriques de garde-fou.

### Calculs et output

```
## 📊 Résultats A/B Test — "[Nom du test]"

### Résultat principal
| Groupe | N | Conversions | Taux | IC 95% |
|--------|---|-------------|------|--------|
| Control | X | X | X.XX% | [X.X% — X.X%] |
| Variant | X | X | X.XX% | [X.X% — X.X%] |

**Lift** : +X.X% relatif ([+X.XX points absolus])
**P-value** : 0.XXX
**Significance** : [✅ Significatif / ❌ Non significatif] (seuil : p < 0.05)
**Puissance** : [X%] — [suffisante ≥80% / insuffisante <80%]

### 🎯 Recommandation

**[🟢 SHIP / 🔴 KILL / 🟡 CONTINUER / ⚠️ INVESTIGUER]**

Justification : [2-3 phrases]

### Garde-fous
| Métrique | Control | Variant | Delta | Statut |
|----------|---------|---------|-------|--------|
| [garde-fou 1] | X | X | +X% | ✅ Stable / ⚠️ Dégradé |
| [garde-fou 2] | X | X | +X% | ✅ / ⚠️ |

### Segmentation (si données disponibles)
| Segment | Lift | Sig. | Note |
|---------|------|------|------|
| [Mobile] | +X% | ✅/❌ | [Le variant performe surtout sur mobile] |
| [Desktop] | +X% | ✅/❌ | |
| [Nouvelle catégorie] | +X% | ✅/❌ | |

### Learnings
- [Ce que ce test nous apprend, même si non significatif]
- [Hypothèse suivante à tester]

### Prochaines étapes
1. [ ] [Action : ship à 100% / lancer variant B / tester sur autre segment]
2. [ ] Documenter dans la base de tests
```

### Arbre de décision

1. P-value < 0.05 ET lift positif ET garde-fous stables → **SHIP**
2. P-value < 0.05 ET lift négatif → **KILL**
3. P-value > 0.05 ET puissance ≥ 80% → **KILL** (le test avait assez de puissance, pas d'effet)
4. P-value > 0.05 ET puissance < 80% → **CONTINUER** (pas assez de données)
5. Lift positif MAIS garde-fou dégradé → **INVESTIGUER** (comprendre le trade-off)

### Règles

1. **Pas de peeking** — ne pas interpréter des résultats avant la fin prévue du test
2. **Significatif ≠ important** — un lift de +0.1% peut être significatif avec assez de volume mais pas worth shipping
3. **Toujours vérifier les garde-fous** — un test qui augmente les demandes mais baisse la qualité est un faux positif
4. **Novelty effect** — si le test a duré < 2 semaines, mettre un caveat
5. **Documenter même les échecs** — un test qui échoue est un learning, pas un gaspillage

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Taux de conversion de baseline (control) pour contexte et comparaison magnitude du lift
2. `wiki/index.md` — Identifier les pages d'expérimentation antérieures pour pattern historique des tests NeedHelp
3. `raw/outputs/experiments/` — Consulter les specs d'expérimentation précédentes si disponibles pour alignement avec design original

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le test interprété (nom, durée, recommandation SHIP/KILL/CONTINUER), p-value, lift, et raison de la décision
- **Résultats complets dans** `raw/outputs/experiments/YYYY-MM-DD_[test-name]_results.md` — Le rapport complet avec tableaux de résultats et analysis segments
