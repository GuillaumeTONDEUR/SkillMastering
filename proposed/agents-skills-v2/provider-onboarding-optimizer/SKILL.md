---
name: provider-onboarding-optimizer
description: >
  Diagnostique et optimise le funnel d'onboarding des prestataires NeedHelp. Déclencher quand
  l'utilisateur dit "optimise l'onboarding prestataire", "funnel prestataire", "activation
  supply", "taux de complétion profil", "conversion inscription", "prestataires qui ne
  s'activent pas", "drop-off prestataire", ou fournit des données de funnel supply-side. Use
  when the user asks to execute, audit, generate, prioritize, or improve work that clearly
  matches provider onboarding optimizer, especially NeedHelp growth, SEO, Ads, CRM, data,
  marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `provider-onboarding-optimizer` workflow or asks for a concrete NeedHelp deliverable in the `provider onboarding optimizer` domain.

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

# Provider Onboarding Optimizer — NeedHelp

## Quand utiliser ce skill

Pour analyser et améliorer le parcours d'activation des nouveaux prestataires — de l'inscription au premier job payé.

## Dépendances

Charge `needhelp-brand-context` pour les personas supply-side.
Peut chaîner vers `email-lifecycle-builder` pour les séquences de relance.
Peut chaîner vers `provider-recruiter` pour remplacer les prestataires perdus.

## Instructions

### Input

Données du funnel d'onboarding (au minimum 3 étapes avec taux) :
- Inscription → Profil complété → Première réponse à une demande → Premier devis envoyé → Premier job complété → Actif à M1

Optionnel : segmenter par catégorie de service, source d'acquisition, zone géo.

### Analyse

```
## 🔧 Diagnostic Onboarding Prestataire

### Funnel actuel
| Étape | Volume | Taux | Drop-off | Benchmark | Statut |
|-------|--------|------|----------|-----------|--------|
| Inscription | X | 100% | - | - | - |
| Profil complété | X | X% | X% | >70% = 🟢 | 🟢🟡🔴 |
| 1ère réponse à demande | X | X% | X% | >50% = 🟢 | 🟢🟡🔴 |
| 1er devis envoyé | X | X% | X% | >40% = 🟢 | 🟢🟡🔴 |
| 1er job complété | X | X% | X% | >25% = 🟢 | 🟢🟡🔴 |
| Actif à M1 | X | X% | X% | >60% = 🟢 | 🟢🟡🔴 |

### 🔴 Goulot d'étranglement principal
[Identifier l'étape avec le plus gros drop-off relatif]
[Expliquer pourquoi c'est probablement le cas]
[Quantifier : "X prestataires/mois sont perdus à cette étape"]

### Recommandations par étape

**Inscription → Profil complété (drop-off : X%)**
- [Recommandation UX : simplifier le formulaire, réduire les champs obligatoires]
- [Recommandation copy : message de progression "Votre profil est à 60%"]
- [Recommandation relance : email J+1 "Complétez votre profil en 3 minutes"]

**Profil complété → Première réponse (drop-off : X%)**
- [Recommandation : envoyer les premières demandes par email/push immédiatement]
- [Recommandation : "first job acceleration" — placement prioritaire pour les nouveaux]
- [Recommandation : tutoriel "Comment répondre à une demande en 30 secondes"]

**Première réponse → Premier job (drop-off : X%)**
- [Recommandation : coaching sur la rédaction de devis qui convertissent]
- [Recommandation : suivi personnalisé après 3 devis sans conversion]
- [Recommandation : garantie "premier client" — lead subventionné si nécessaire]

### Messages de relance suggérés
[Pour chaque point de drop-off, proposer le message email/SMS/push de relance]

### Impact estimé
| Amélioration | Scénario | Impact |
|-------------|----------|--------|
| +10pts sur complétion profil | Conservateur | +X prestataires actifs/mois |
| +15pts sur première réponse | Modéré | +X prestataires actifs/mois |
| Combiné | Optimiste | +X prestataires actifs/mois |
```

### Règles

1. **Le aha moment prestataire = premier job payé** — tout le funnel doit accélérer vers ce moment
2. **La demande est le meilleur outil d'activation** — un prestataire qui reçoit des demandes pertinentes rapidement après inscription a 3× plus de chances de rester
3. **Simplicité du profil** — chaque champ supplémentaire obligatoire réduit la complétion de ~5-10%
4. **Rapide > parfait** — un profil à 70% complété qui reçoit des demandes bat un profil à 100% qui attend 2 semaines
5. **Segmenter** — le funnel d'un plombier (urgences, forte demande) est différent de celui d'un jardinier (saisonnier, planifié)

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Personas supply-side, catégories de service, géographie
2. `wiki/entities/market/needhelp.md` — Contexte supply (nombre de prestataires actifs, taux d'activation historiques)
3. `wiki/concepts/marketplace/mise-en-relation-qualifiee.md` — Stratégie de matching et qualité des demandes
4. `wiki/index.md` — Accès au catalogue wiki pour identifier les insights onboarding précédents

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le diagnostic du funnel (étape critique, drop-off %), les recommandations priorisées, et les impacts estimés en nombre de prestataires retenus
