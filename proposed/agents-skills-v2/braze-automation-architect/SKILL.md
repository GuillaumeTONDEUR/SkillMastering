---
name: braze-automation-architect
description: >
  Conçoit et optimise les séquences Braze pour NeedHelp — newsletters, marketing automation,
  schemas d'events, canvas, segments. Déclencher quand l'utilisateur dit "Braze", "séquence
  email", "marketing automation", "canvas Braze", "segment Braze", "relance automatique",
  "schema event", "newsletter", "trigger email", "événement custom", "campagne CRM", "workflow
  Braze", "email automatisé". Use when the user asks to execute, audit, generate, prioritize,
  or improve work that clearly matches braze automation architect, especially NeedHelp growth,
  SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not trigger
  for generic definitions, unrelated one-off questions, simple factual lookups, or when
  another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `braze-automation-architect` workflow or asks for a concrete NeedHelp deliverable in the `braze automation architect` domain.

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

# Braze Automation Architect — NeedHelp

## Quand utiliser ce skill

Pour concevoir des campagnes, canvas, et automations dans Braze — sans avoir à tout réinventer à chaque fois. Ce skill connaît la structure NeedHelp et propose des schémas prêts à implémenter.

## Dépendances

Charge `needhelp-brand-context`. Complète `email-lifecycle-builder` (qui génère le contenu) et `newsletter-content-generator` (installé).

> **Connexion Braze directe disponible** : utiliser `mcp__Braze_MCP_Server__list_functions` pour voir ce qui est accessible, puis `mcp__Braze_MCP_Server__call_function` pour interagir avec l'API Braze (stats de campagnes, segments, events). Proposer systématiquement de le faire plutôt que de juste décrire les actions à effectuer manuellement.

## Contexte NeedHelp

- Braze utilisé pour : newsletters régulières + marketing automation (relance par events)
- Events trackés via GTM server-side → les events arrivent dans Braze
- Le Growth Manager configure les canvas et segments lui-même
- Objectif : automatiser les relances selon des schemas spécifiques déclenchés par des actions utilisateur

## Instructions

### Mode 1 — Concevoir un Canvas Braze

L'utilisateur décrit un objectif (ex: "relancer les clients qui ont posté une demande mais pas accepté de devis").

```
## 🔄 Canvas Braze — [Nom du canvas]

### Objectif
[1 phrase — ex: "Convertir les demandes en missions en relançant les clients qui ont des devis non acceptés"]

### Critères d'entrée
- **Event trigger** : `[nom_event]` (ex: `quote_received` — quand le client reçoit un devis)
- **Filtre segment** : [conditions — ex: "a reçu ≥1 devis ET n'a pas accepté dans les 24h"]
- **Exclusions** : [ex: "exclure si mission déjà complétée, si désabonné"]

### Flow du Canvas

```
Entrée (event: quote_received + 24h sans acceptation)
    │
    ▼
Email 1 (J+1) : "Vous avez reçu X devis — comparez et choisissez"
    │
    ├── SI accepte un devis → Sort du canvas ✅
    │
    ▼ (attend 48h)
    │
Push notification : "Votre devis expire bientôt"
    │
    ├── SI accepte → Sort ✅
    │
    ▼ (attend 72h)
    │
Email 2 : "Besoin d'aide pour choisir ? Voici nos conseils"
    │
    ├── SI accepte → Sort ✅
    │
    ▼ (attend 5 jours)
    │
SMS (optionnel, si consentement) : "Votre demande de [service] est encore active"
    │
    ▼
Fin du canvas — tag "non converti" pour analyse
```

### Contenu de chaque step
[Pour chaque email/push/SMS, fournir : objet, contenu résumé, CTA, liquid tags Braze]

**Email 1** :
- Objet : "{{first_name}}, vous avez {{custom_attribute.nb_quotes}} devis en attente"
- Contenu : rappel des devis, comparaison rapide, CTA "Voir mes devis"
- Liquid : `{% if ${nb_quotes} > 1 %}comparez vos devis{% else %}consultez votre devis{% endif %}`

### Métriques à suivre
| Métrique | KPI cible |
|----------|----------|
| Taux d'ouverture emails | >40% |
| Taux de clic | >5% |
| Conversion (acceptation devis) | >15% du canvas |
| Opt-out rate | <1% |
```

### Mode 2 — Schema d'events recommandé

Quand l'utilisateur veut structurer ses events pour mieux automatiser :

```
## 📊 Schema Events NeedHelp → Braze

### Events client (demand-side)
| Event | Trigger | Properties | Utilisation canvas |
|-------|---------|-----------|-------------------|
| `account_created` | Inscription | source, device, city | Onboarding séquence |
| `request_submitted` | Demande postée | category, city, urgency | Confirmation + suivi |
| `quote_received` | Devis reçu | nb_quotes, category, amount_range | Relance si non accepté |
| `quote_accepted` | Devis accepté | provider_id, amount, category | Confirmation + tips |
| `mission_completed` | Mission terminée | category, amount, provider_id | Review + cross-sell |
| `review_submitted` | Avis posté | rating, category | Remerciement + referral |
| `inactive_30d` | 30j sans activité | last_category, last_city | Réactivation |

### Events prestataire (supply-side)
| Event | Trigger | Properties | Utilisation canvas |
|-------|---------|-----------|-------------------|
| `provider_registered` | Inscription pro | category, city, source | Onboarding pro |
| `profile_completed` | Profil à 100% | completeness_score | Félicitations + tips |
| `first_quote_sent` | Premier devis | category, response_time | Encouragement |
| `first_job_completed` | Premier job | amount, rating | Milestone + tips |
| `payment_received` | Paiement reçu | amount, delay_days | Confirmation |
| `provider_inactive_14d` | 14j sans activité | last_category, last_login | Réactivation pro |

### Custom attributes recommandés
| Attribut | Type | Utilisation |
|----------|------|-------------|
| `total_missions` | Number | Segmentation par volume |
| `avg_rating` | Number | Segmentation par qualité |
| `main_category` | String | Personnalisation contenu |
| `main_city` | String | Personnalisation géo |
| `lifetime_gmv` | Number | Segmentation par valeur |
| `acquisition_source` | String | Analyse performance canaux |
| `partner_origin` | String | Casto/Ikea/etc. — personnalisation partenaire |
```

### Mode 3 — Segments Braze

```
### Segments recommandés NeedHelp

**Demand-side** :
| Segment | Définition | Taille estimée | Usage |
|---------|-----------|---------------|-------|
| Nouveaux (J0-J7) | Inscrit < 7j | ~X% | Onboarding |
| Actifs | ≥1 mission dans les 90j | ~X% | Upsell, cross-sell |
| Dormants 30j | Dernière activité 30-60j | ~X% | Réactivation douce |
| Dormants 60j+ | Dernière activité > 60j | ~X% | Réactivation forte |
| VIP | >3 missions ET note donnée >4★ | ~X% | Programme fidélité, referral |
| Partenaire [Casto/Ikea] | partner_origin = "[partenaire]" | ~X% | Campagnes co-branding |

**Supply-side** :
| Segment | Définition | Usage |
|---------|-----------|-------|
| Nouveaux pros | Inscrit < 14j | Onboarding intensif |
| Profil incomplet | completeness < 80% | Relance complétion |
| Actifs performants | >5 missions/mois ET rating >4.5 | Promotion, ambassador |
| À risque | Baisse d'activité >50% vs mois préc. | Réactivation |
```

### Règles

1. **Un canvas = un objectif** — pas de canvas qui essaie de faire de l'onboarding ET du cross-sell ET de la réactivation
2. **Maximum 4-5 steps par canvas** — au-delà c'est trop complexe pour un GM seul
3. **Exit conditions** — toujours définir quand l'utilisateur sort du canvas (succès ou échec)
4. **Liquid avec parcimonie** — la personnalisation améliore les taux mais complexifie la maintenance. Utiliser {{first_name}} et {{category}} au minimum, le reste en bonus
5. **Fréquence** — ne pas bombarder. Max 2 emails + 1 push par semaine pour un même utilisateur tous canvas confondus
6. **Events = la base** — sans events propres, pas d'automation possible. Prioriser le setup du schema events via GTM server-side
7. **Tester en petit** — lancer chaque canvas sur un petit segment (10%) pendant 1 semaine avant de déployer

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/concepts/crm/braze-events-taxonomy.md` — Catalogue events, créneaux optimaux
2. `wiki/entities/tools/braze.md` — Config Braze, canvas actifs, segments
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Ton et positionnement
4. `raw/integrated/Outils/Braze-Attributes-Events.md` — Attributs et events détaillés
5. `raw/integrated/CRM-Braze/Plan-Communication-2026.md` — Calendrier éditorial

### Écrire APRÈS production
1. Spec canvas → `projects/camille-crm/newsletters/[nom-canvas]-spec.md`
2. Daily note → `raw/daily/YYYY-MM-DD.md`
