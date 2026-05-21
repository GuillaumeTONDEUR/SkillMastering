---
name: referral-program-designer
description: >
  Conçoit un programme de parrainage complet pour NeedHelp, adapté aux deux côtés de la
  marketplace. Déclencher quand l'utilisateur dit "programme de parrainage", "referral",
  "parrainage client", "parrainage prestataire", "viralité", "bouche à oreille", "programme
  d'invitation". Use when the user asks to execute, audit, generate, prioritize, or improve
  work that clearly matches referral program designer, especially NeedHelp growth, SEO, Ads,
  CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for
  generic definitions, unrelated one-off questions, simple factual lookups, or when another
  more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `referral-program-designer` workflow or asks for a concrete NeedHelp deliverable in the `referral program designer` domain.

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

# Referral Program Designer — NeedHelp

## Quand utiliser ce skill

Pour concevoir ou optimiser le programme de parrainage NeedHelp — côté client, côté prestataire, ou cross-side.

## Dépendances

Charge `needhelp-brand-context` pour les unit economics et le tone of voice.

## Instructions

### Input

- **Budget mensuel** alloué au programme (ou fourchette)
- **Objectif** : X nouveaux clients / X nouveaux prestataires / les deux
- **Incentive max acceptable** par parrainage (ou laisser le skill recommander basé sur le CAC)
- **Canaux disponibles** : email, SMS, in-app, post-booking, dashboard

### Output

```
## 🎁 Programme de Parrainage NeedHelp

### Mécanique

#### Côté Client → Client
- **Parrain reçoit** : [€X de crédit sur sa prochaine mission]
- **Filleul reçoit** : [€X de réduction sur sa première mission]
- **Condition de déclenchement** : [le filleul complète sa première mission]
- **Framing recommandé** : "Offrez [€X] à un proche" (framing cadeau > framing égoïste)
- **Plafond** : [X parrainages max / mois — anti-fraude]

#### Côté Prestataire → Prestataire
- **Parrain reçoit** : [€X en cash / réduction de commission sur X missions]
- **Filleul reçoit** : [boost de visibilité sur ses X premières demandes]
- **Condition de déclenchement** : [le filleul complète son premier job]
- **Framing recommandé** : "Parrainez un collègue, gagnez [€X]"

#### Cross-side (optionnel)
- Client qui ramène un prestataire : [récompense spéciale — crédits + badge]
- Prestataire qui ramène un client : [crédit sur prochaine commission]

### Points d'entrée (où proposer le parrainage)

| Moment | Canal | Message | Priorité |
|--------|-------|---------|----------|
| Post-mission réussie (client) | Email + in-app | "Satisfait ? Offrez [€X] à un proche" | 🔴 P0 |
| Dashboard prestataire | In-app | Bandeau permanent "Parrainez, gagnez" | 🔴 P0 |
| Email de confirmation mission | Email | PS avec lien de parrainage | 🟠 P1 |
| Page "Mon compte" | Web/app | Section dédiée avec lien + stats | 🟠 P1 |
| Réponse à un avis 5★ | Email auto | "Vous avez adoré ? Partagez !" | 🟡 P2 |

### Copy des messages clés

**Email post-mission (client)** :
Objet : "Offrez [€X] à un proche — et recevez [€X] aussi"
Corps : [3-4 lignes + CTA "Inviter un proche"]

**Notification in-app (prestataire)** :
"Vous connaissez un [métier] de confiance ? Parrainez-le et recevez [€X] quand il complète sa première mission."

**Landing de parrainage** :
Headline + explication en 3 étapes + CTA

### Projections ROI

| Métrique | Estimation |
|----------|-----------|
| Taux de partage (% d'utilisateurs qui partagent) | 5-15% |
| Taux de conversion invite → inscription | 10-25% |
| Taux de conversion inscription → première mission | 20-40% |
| Coût par acquisition via referral | €[X] (vs CAC standard €[X]) |
| ROI estimé du programme | [X]× |

### Anti-fraude
- Vérification : parrain et filleul doivent avoir des emails/téléphones différents
- IP check : pas de double compte depuis la même IP
- Délai : récompense versée X jours après la mission (pas immédiatement)
- Plafond : max [X] parrainages/mois par utilisateur
```

### Règles

1. **Le framing "cadeau" bat le framing "gain"** — toujours formuler comme "Offrez X à un ami" plutôt que "Invitez des amis pour gagner X"
2. **Récompense au résultat** — la récompense se déclenche quand le filleul UTILISE le service, pas juste à l'inscription
3. **Calibrer sur le CAC** — l'incentive total (parrain + filleul) doit être < au CAC standard du canal le plus cher
4. **Simplicité** — un utilisateur doit comprendre le programme en 10 secondes. Pas de conditions complexes
5. **Données réelles** — baser les projections sur les vrais taux de conversion NeedHelp si disponibles

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Unit economics (CAC par canal, LTV), tone of voice, segmentation clients/prestataires
2. `wiki/entities/market/needhelp.md` — Contexte marketplace (CA, modèle B2B2C, take rate)
3. `wiki/concepts/marketplace/ton-de-marque-needhelp.md` — Positionnement et tone pour les communications de parrainage
4. `wiki/index.md` — Catalogue wiki pour contextualiser les stratégies de croissance existantes

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger la mécanique de programme conçue (incentives, points d'entrée, ROI estimé), les décisions prises sur le framing, et les prochaines étapes de test
