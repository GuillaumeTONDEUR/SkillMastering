---
name: churn-reactivation-strategist
description: >
  Conçoit des stratégies de réactivation pour les utilisateurs dormants NeedHelp, côté client
  ET prestataire. Déclencher quand l'utilisateur dit "réactivation", "win-back", "utilisateurs
  dormants", "churn", "inactifs", "relancer les dormants", "campagne de réengagement",
  "prestataires inactifs", "clients perdus". Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches churn reactivation strategist,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `churn-reactivation-strategist` workflow or asks for a concrete NeedHelp deliverable in the `churn reactivation strategist` domain.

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

# Churn Reactivation Strategist — NeedHelp

## Quand utiliser ce skill

Pour concevoir une campagne de réactivation ciblée quand un segment d'utilisateurs devient inactif.

## Dépendances

Charge `needhelp-brand-context`. Chaîne vers `email-lifecycle-builder` pour les séquences complètes.

## Instructions

### Input

- **Segment** : clients ou prestataires
- **Durée d'inactivité** : 30j / 60j / 90j+
- **Catégorie** (optionnel) : filtre par type de service
- **Raison probable** (optionnel) : pas assez de demandes, mauvaise expérience, trouvé ailleurs, saisonnalité

### Output

```
## 🔄 Stratégie de réactivation — [Segment] dormants [X]j

### Diagnostic
- **Volume estimé** : X utilisateurs concernés
- **Raison probable principale** : [analyse basée sur le segment]
- **Potentiel de récupération** : [benchmark : ~11% à 30j, ~5% à 60j, ~2% à 90j]

### Séquence tiered

| Touch | Timing | Canal | Approche | Incentive |
|-------|--------|-------|----------|-----------|
| 1 | J+0 | Email | Reminder doux | Aucun |
| 2 | J+4 | Email + Push | Valeur + data | Léger (ex: -10%) |
| 3 | J+10 | SMS | Urgence douce | Moyen (ex: €X crédit) |
| 4 | J+18 | Email | Dernier essai + sondage | Fort (ex: €X crédit) |

**Touch 1 — Reminder doux**
Canal : Email
Objet : [adapté au segment — client: "Un projet en tête ?" / prestataire: "Des clients vous cherchent"]
Message : [4-5 lignes — rappeler la valeur, pas de pression, pas d'incentive]

**Touch 2 — Valeur + data**
Canal : Email + push notification
Objet : [client: "X demandes de [catégorie] près de chez vous ce mois" / prestataire: "X demandes non pourvues dans votre zone"]
Message : [montrer ce qu'ils ratent avec des données concrètes + incentive léger]

**Touch 3 — Urgence douce**
Canal : SMS (court, 160 chars max)
Message : [client: "Votre crédit de €X expire dans 7 jours. Postez votre demande : [lien]" / prestataire: "[X] clients cherchent un [métier] à [ville]. Réactivez votre profil : [lien]"]

**Touch 4 — Dernier essai + sondage**
Canal : Email
Objet : "On ne vous dérange plus après ça"
Message : [offre finale + mini-sondage 1 question "Pourquoi êtes-vous parti ?" avec 4 choix]

### Variantes par raison de churn

| Raison | Argument principal | Incentive adapté |
|--------|-------------------|-----------------|
| Pas assez de demandes (supply) | "X nouvelles demandes ce mois" | Leads garantis |
| Mauvaise expérience | "Nous avons amélioré [X]" | Crédit + support dédié |
| Trouvé ailleurs | "Ce qui a changé depuis" | Offre compétitive |
| Saisonnalité | "La saison [X] arrive" | Early bird discount |

### Métriques de suivi
| Métrique | Cible | Seuil d'arrêt |
|----------|-------|---------------|
| Taux de réactivation | >8% (30j) / >4% (60j) | <2% → arrêter |
| Coût par réactivation | < CAC standard | > 1.5× CAC → non rentable |
| Rétention post-réactivation M3 | >40% | <20% → revoir la stratégie |
| Taux de désabonnement | <3% de la séquence | >5% → revoir le copy/fréquence |

### Quand arrêter
- Après 90j d'inactivité + 4 touches sans réponse → marquer comme churné
- Coût par réactivation > 1.5× le CAC → non rentable, arrêter
- Si le réactivé rechurn dans les 30j → le segment n'est pas récupérable avec cette approche
```

### Règles

1. **Maximum 4 touches** — au-delà, c'est du harcèlement
2. **Escalade progressive** — jamais d'incentive fort en première touche
3. **Le SMS est un canal premium** — 1 SMS max dans la séquence, et seulement pour les dormants 60j+ avec un vrai incentive
4. **Sondage en dernière touche** — les données de churn sont précieuses même si l'utilisateur ne revient pas
5. **ROI obligatoire** — toujours calculer si le coût de réactivation est inférieur au CAC. Sinon, mieux vaut acquérir un nouveau client
6. **Prestataire ≠ Client** — les arguments sont radicalement différents. Ne pas mélanger les séquences

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `wiki/concepts/crm/segmentation-clients.md` — Définition des segments dormants NeedHelp (client vs prestataire), critères d'inactivité, tailles de cohortes
2. `wiki/concepts/crm/email-lifecycle.md` — Patterns d'email existants pour éviter duplication et s'aligner sur le tone
3. `wiki/entities/market/needhelp.md` — CAC actuel (demand et supply) pour calculer le ROI de réactivation
4. `wiki/index.md` — Consulter pour identifier les pages de CRM et rétention pertinentes

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le segment ciblé (client/prestataire), durée d'inactivité, taille estimée, et la séquence recommandée
- **Stratégies complètes dans** `raw/outputs/reactivation/YYYY-MM-DD_[segment]_[inactivity-period]_strategy.md` — La stratégie détaillée pour référence future
