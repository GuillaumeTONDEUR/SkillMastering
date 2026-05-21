---
name: email-lifecycle-builder
description: >
  Génère des séquences email lifecycle complètes pour NeedHelp — onboarding client, onboarding
  prestataire, post-mission, réactivation, cross-sell, saisonnier. Déclencher quand
  l'utilisateur dit "crée une séquence email", "lifecycle email", "onboarding email",
  "séquence de relance", "drip campaign", "emails automatiques", "welcome sequence", "séquence
  prestataire", "win-back email", ou mentionne Braze, Customer.io, ou tout outil d'email
  automation. Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches email lifecycle builder, especially NeedHelp growth, SEO, Ads, CRM,
  data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `email-lifecycle-builder` workflow or asks for a concrete NeedHelp deliverable in the `email lifecycle builder` domain.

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

# Email Lifecycle Builder — NeedHelp

## Quand utiliser ce skill

Pour créer ou optimiser les séquences d'emails automatisés de NeedHelp, côté client comme côté prestataire. Chaque séquence est un parcours complet avec timing, contenu, et logique de branchement.

## Dépendances

Charge `needhelp-brand-context` pour le tone of voice.
Peut chaîner avec `newsletter-html-generator` (existant) pour produire le HTML Braze-ready.

## Instructions

### Étape 1 — Identifier le type de séquence

Demander à l'utilisateur quel type de séquence il veut. Types prédéfinis :

| Type | Cible | Objectif | Nb emails typique |
|------|-------|----------|-------------------|
| `onboarding-client` | Nouveau client | Première demande → première mission complétée | 5-6 |
| `onboarding-prestataire` | Nouveau prestataire | Inscription → premier job payé | 6-8 |
| `post-mission` | Client après mission | Review → cross-sell → referral | 3-4 |
| `reactivation-client` | Client dormant 30/60/90j | Retour sur la plateforme | 3-4 |
| `reactivation-prestataire` | Prestataire inactif | Reprendre l'activité | 3-4 |
| `cross-sell` | Client ayant utilisé 1 catégorie | Découvrir une autre catégorie | 2-3 |
| `saisonnier` | Base complète | Anticiper un pic de demande | 2-3 |
| `custom` | Sur mesure | Selon le brief | Variable |

### Étape 2 — Générer la séquence

Pour chaque email de la séquence, produire :

```
### Email [N] — [Nom descriptif]
**Timing** : J+[X] après [événement déclencheur]
**Condition** : [condition d'envoi — ex: "si profil complété" / "si pas d'action depuis email précédent"]
**Segment** : [demand-side / supply-side / sous-segment spécifique]

**Objet** : [objet principal] (XX chars)
**Objet B** : [variante A/B] (XX chars)
**Pré-header** : [texte de preview] (max 80 chars)

**Contenu** :
[Corps de l'email complet — 100-200 mots]
[Inclure : accroche, corps, CTA, PS si pertinent]

**CTA principal** : [texte du bouton] → [URL de destination]
**CTA secondaire** : [texte optionnel] → [URL]

**KPI attendu** :
- Open rate cible : [X%]
- CTR cible : [X%]
```

### Templates par type de séquence

#### `onboarding-client`
```
Email 1 (J+0) : Bienvenue — confirmer l'inscription, montrer la valeur, CTA "poster votre première demande"
Email 2 (J+1) : Comment ça marche — 3 étapes simples, rassurer sur la sécurité
  → SI demande postée : skip vers email 4
  → SI pas de demande : continuer
Email 3 (J+3) : Social proof — témoignages de clients satisfaits, "X missions réalisées près de chez vous"
Email 4 (J+1 après première demande) : Suivi demande — statut, comment choisir un prestataire
Email 5 (J+1 après première mission) : Feedback — demander un avis, CTA review
Email 6 (J+7 après première mission) : Cross-sell — "Et si vous aviez aussi besoin de [autre service] ?"
```

#### `onboarding-prestataire`
```
Email 1 (J+0) : Bienvenue pro — confirmer, prochaines étapes (compléter profil)
Email 2 (J+1) : Compléter votre profil — tips pour un profil qui convertit, exemples
  → SI profil complété : skip vers email 4
  → SI pas complété : continuer
Email 3 (J+3) : Relance profil — "Votre profil est à X% — complétez-le pour recevoir des demandes"
Email 4 (J+1 après profil complété) : Premiers pas — comment répondre aux demandes, temps de réponse idéal
Email 5 (J+3 après profil) : Demandes dans votre zone — "X demandes de [métier] cette semaine à [ville]"
Email 6 (J+7) : Success story — témoignage d'un prestataire qui réussit, revenus moyens
Email 7 (J+1 après premier job) : Félicitations — premier job complété, CTA demander un avis client
Email 8 (J+14) : Check-in — comment ça se passe, support disponible, tips avancés
```

#### `reactivation-client`
```
Email 1 (J+30 inactivité) : Reminder doux — "Ça fait un moment ! Un projet en tête ?"
Email 2 (J+37) : Incentive — offre de bienvenue retour (réduction ou crédit)
  → SI réactivé : séquence terminée
Email 3 (J+44) : Urgence — "Dernière chance pour votre offre de [X€]"
Email 4 (J+60) : Dernier essai — "Vous nous manquez" + sondage "pourquoi êtes-vous parti ?"
```

### Règles de rédaction

1. **Tone of voice NeedHelp** : direct, rassurant, professionnel. Pas de familiarité excessive.
2. **Personnalisation** : utiliser les variables Braze quand pertinent : `{{first_name}}`, `{{city}}`, `{{service_category}}`, `{{last_service_date}}`
3. **Longueur** : 100-200 mots par email. Les emails d'onboarding peuvent aller jusqu'à 250 mots. Les emails de réactivation doivent être courts (80-120 mots).
4. **CTA unique** : un seul objectif par email. Si 2 CTA, un est principal (bouton), l'autre est secondaire (lien texte).
5. **Objets d'email** : 30-50 caractères idéalement. Personnalisés avec le prénom ou la ville quand possible. Pas de ALL CAPS, pas de spam words ("GRATUIT", "URGENT", "!!!")
6. **Mobile-first** : les emails sont lus sur mobile. Phrases courtes, paragraphes de 2-3 lignes max.
7. **Données réelles** : intégrer des chiffres NeedHelp quand disponibles ("500+ pros à Paris", "réponse en 2h en moyenne"). Ne JAMAIS inventer.
8. **PS** : ajouter un PS dans le dernier email de chaque séquence — c'est l'élément le plus lu après l'objet.
9. **Désabonnement** : ne jamais mentionner le lien de désabonnement dans le body (il est dans le footer template).

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Tone of voice, personas (client/prestataire) pour adapter les emails
2. `wiki/concepts/crm/` — Patterns email existants et contexte Braze (si exists)
3. `wiki/entities/tools/braze.md` — Configuration Braze, événements disponibles, variables personnalisation
4. `wiki/index.md` — Catalogue wiki pour identifier les pages pertinentes

### Écrire après avoir produit un output

- **Output folder** `projects/camille-crm/newsletters/` — Chaque séquence email lifecycle dans : `YYYYMMDD_email-sequence_[type]_[cible].md`
- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger type de séquence, nombre emails, segmentation, événements de branchement, KPIs attendus
- **Braze ready** — Si la séquence est prête pour import Braze, signaler dans daily note pour chaining avec `newsletter-html-generator`
