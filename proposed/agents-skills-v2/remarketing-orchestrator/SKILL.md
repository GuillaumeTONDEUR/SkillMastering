---
name: remarketing-orchestrator
description: >
  Orchestre le remarketing NeedHelp multi-canal (Ads Google/Meta, display retargeting, RLSA,
  Braze sync). Crée et gère les audiences, les séquences de retargeting, la coordination entre
  email (Braze) et ads (Google/Meta) pour éviter overexposure. Complémentaire de #09
  email-lifecycle-builder (email only) en couvrant la partie ads. Orchestré par Ads-Agent
  (primaire) + CRM-Agent (secondaire pour sync audiences). Use when the user asks to execute,
  audit, generate, prioritize, or improve work that clearly matches remarketing orchestrator,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `remarketing-orchestrator` workflow or asks for a concrete NeedHelp deliverable in the `remarketing orchestrator` domain.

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

# 🔄 Remarketing Orchestrator — Skill #55

> Coordination cross-canal du retargeting : ads + email + display. Anti-overexposure + uplift mesurable.

---

## Quand déclencher ce skill

- **Stratégie** : GT veut structurer ou refresh le remarketing global NeedHelp
- **Tactique** : lancer une séquence remarketing post-campagne (clients qui ont vu mais pas converti)
- **Diagnostic** : audit de l'existant (doublons ads/email ? overexposure ?)
- **Nouvelle audience** : client qui a abandonné la demande en mid-funnel → séquence dédiée
- **Calendrier** : post-weekend = relance demands non finalisées
- **Intégration** : ajouter un nouveau canal au remarketing (ex: TikTok retargeting)

---

## Ce que fait ce skill

### A. Mapping des audiences existantes

1. **Google Ads** : liste des audiences custom (pixel-based, YouTube, similar, customer match)
2. **Meta** (Facebook + Instagram) : Custom Audiences, Lookalike, value-based
3. **Braze** : segments dormants, abandonists, clients inactifs
4. **GA4 / GTM SS** : events custom qui nourrissent les audiences (#31 helper)

Sortie : `raw/outputs/remarketing/audience-map.md` — inventaire cross-canal

### B. Détection overexposure

1. **Même user multiple canaux** : si user dans Braze segment X **ET** Google audience X **ET** Meta audience X → 3 touches simultanées
2. **Fréquence** : cap global par user (ex: max 5 touches/semaine tous canaux)
3. **Flag overexposure** : recommandation d'exclure ou d'alterner

### C. Séquences de remarketing structurées

Modèle standard NeedHelp :
| Délai depuis trigger | Canal prioritaire | Message type |
|---------------------|-------------------|--------------|
| J+0 à J+2 | Email (Braze) | Reminder doux, lien direct |
| J+3 à J+7 | Ads Display (Google/Meta) | Social proof, reviews prestataires |
| J+8 à J+14 | Ads Search RLSA | Intent keyword + offer si pertinent |
| J+15 à J+30 | Email win-back (Braze) | Offre/incitation + FAQ |
| J+31+ | Exclusion | Fatigué, stop sinon burn brand |

Adapté par catégorie (plombier urgent ≠ travaux rénovation).

### D. Coordination Braze × Ads (via `gtm-serverside-helper` #31)

1. **User ouvre email Braze** → event server-side → exclusion temporaire Ads display (24h)
2. **User click sur Ad** → event → exclusion email Braze (48h)
3. **User convertit** → exclusion de toutes les audiences remarketing
4. **User qualifié "no interest"** (unsub, refus survey) → exclusion permanente remarketing

### E. Audit uplift

1. **Groupe contrôle** : user similaires non exposés au remarketing (via holdout segment)
2. **Mesure incrémentalité** : conversion rate exposed vs control
3. **Breakdown canal** : quel canal génère le + d'uplift ?
4. **Reco budget shift** si un canal surperforme

### F. RLSA (Remarketing Lists for Search Ads)

1. **Audiences Google Ads** : users ayant visité needhelp.com dans les N derniers jours
2. **Bid modifiers** : +30% sur search quand user déjà visiteur
3. **Enchères différentielles** par profondeur funnel (visiteur homepage vs abandoniste demand)

---

## Workflow type — "Structure le remarketing post-campagne Pâques"

```
GT : "Remarketing pour les users qui ont visité pendant la campagne Pâques mais pas converti"
  │
  ▼
Tier 0 — Mapping audiences
  - Braze : segment "vu campagne pâques J-7 à J-1 + non conv" → N users
  - Google Ads : audience pixel "homepage Q1 2026" → N users  
  - Meta : Custom Audience "engaged reviewers" → N users
  - Recoupement estimé : 30% multi-canal
  │
  ▼
Tier 0 — Séquence proposée
  - J+0-2 : email Braze "Vous cherchiez un plombier ? 3 pros dispo cette semaine"
  - J+3-7 : Google Display social proof
  - J+8-14 : Search RLSA +25% bid sur "plombier [ville]"
  - J+15-30 : Email win-back si pas de conversion
  - Exclusion globale : convertis + unsub
  │
  ▼
Tier 1 — Audiences créées en draft (non activées)
  - Google Ads audience "Pâques 2026 - J+3 to J+14"
  - Meta audience similaire
  - Braze segment + Canvas draft
  - GTM SS events pour coordination (via #31)
  │
  ▼
Tier 2 — Proposition activation à GT
  - Budget : 5k€/mois
  - Durée : 6 semaines
  - KPI cible : +0.8 CVR vs baseline, uplift mesurable via holdout
```

---

## Scope d'écriture

```yaml
write_allowed:
  - projects/pierre-strategy/submissions/**
  - raw/outputs/remarketing/**   # NOUVEAU dossier
  - raw/outputs/remarketing/audience-map.md
  - raw/outputs/braze-drafts/**   # partage avec CRM-Agent
  - raw/daily/YYYY-MM-DD.md (section remarketing)
```

**Interdits** :
- Activation live d'audiences Ads (Tier 2 strict)
- Send Braze (Tier 2 strict — CRM-Agent coordination)
- Modif GTM production (Tier 2 via Data-Agent / Michel)
- Delete audiences existantes (Tier 3)

---

## Data-sensible — seuil 18/20

- Taille d'audience = sourcée (snapshot daté Google Ads / Meta Business / Braze)
- CVR, CPA remarketing = règle conversion 7j respectée
- Uplift incrémental = calcul statistiquement significatif (via `#21 ab-test-results-interpreter`)
- Reach / impressions / frequency = export daté

---

## 🔗 Collaboration

- **Ads-Agent** (primaire) : toutes les actions Ads display/search/RLSA
- **CRM-Agent** (secondaire) : toute action Braze + sync audiences
- **Data-Agent** : mesure uplift, holdout, attribution cross-canal
- **Peer review Tier 2** : **Data-Agent** (mesure d'incrémentalité + règle conversion) + **CRM-Agent** (si Braze impliqué)

---

## Dépendances (skills à chaîner)

- `#26 ads-daily-optimizer` (exécution Ads courante)
- `#29 braze-automation-architect` (Canvas Braze)
- `#09 email-lifecycle-builder` (séquences email qui alimentent le remarketing)
- `#31 gtm-serverside-helper` (coordination events cross-canal)
- `#33 metabase-query-builder` (mesure uplift)
- `#21 ab-test-results-interpreter` (significativité)

---

## ⚠️ Limites

1. **Pas d'activation live audiences** (Tier 2 toujours — touche users réels)
2. **Pas de purge d'audiences existantes** (Tier 3 — audit historique perdu)
3. **Coordination Braze × Ads** dépend de GTM SS mature — si events manquants, flag dans self_doubt
4. **Attribution cross-canal** imparfaite (cookies 1st party limités, walled gardens) — flag incertitudes
5. **RGPD** : toute audience custom = check conformité (opt-in valide, retention policy). Si doute → escalation à GT

---

## Cadence recommandée

| Fréquence | Trigger |
|-----------|---------|
| À la demande | GT déclenche (post-campagne, nouvelle strat) |
| Mensuel | Audit global du remarketing (overexposure, fatigue, uplift) |
| Post-campagne majeure | Séquence dédiée (Pâques, Rentrée, Saint-Valentin, etc.) |
| Trimestriel | Refresh audiences (renouvellement lookalike, refresh social proof créas) |

---

*Remarketing Orchestrator v1.0 — #55 — 2026-04-17*
