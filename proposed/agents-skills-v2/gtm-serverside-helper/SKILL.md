---
name: gtm-serverside-helper
description: >
  Aide à configurer et debugger le Google Tag Manager server-side de NeedHelp. Déclencher
  quand l'utilisateur dit "GTM", "Tag Manager", "server-side", "event tracking", "tag",
  "trigger GTM", "variable GTM", "dataLayer", "conversion tracking", "pixel", "CAPI", "server
  container", "événement custom", "debug GTM", "tag qui ne fire pas". Use when the user asks
  to execute, audit, generate, prioritize, or improve work that clearly matches gtm serverside
  helper, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `gtm-serverside-helper` workflow or asks for a concrete NeedHelp deliverable in the `gtm serverside helper` domain.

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

# GTM Server-Side Helper — NeedHelp

## Quand utiliser ce skill

Pour aider le Growth Manager à configurer, modifier ou debugger son setup GTM server-side en autonomie (sans dev).

## Contexte NeedHelp

- GTM server-side en place (Google Cloud)
- Le GM gère les tags en autonomie — c'est un avantage majeur
- Tags critiques : Google Ads conversion, Facebook CAPI, Google Analytics 4, Bing UET
- Events trackés alimentent aussi Braze
- Pas d'accès à la codebase → tout passe par GTM

## Instructions

### Mode 1 — Configurer un nouveau tag/event

L'utilisateur décrit ce qu'il veut tracker.

Produire :
```
## 🏷️ Configuration GTM — [Nom de l'event]

### DataLayer push (côté client)
```javascript
dataLayer.push({
  'event': '[event_name]',
  '[parameter_1]': '[value]',
  '[parameter_2]': '[value]'
});
```

### Tag client-side
- **Type** : [GA4 Event / Custom HTML / etc.]
- **Trigger** : Custom Event = `[event_name]`
- **Paramètres à envoyer** : [liste]

### Tag server-side
- **Client** : [GA4 / Custom]
- **Tag** : [Google Ads Conversion / Facebook CAPI / etc.]
- **Mapping des paramètres** :
  | Paramètre source | Paramètre destination | Notes |
  |-----------------|----------------------|-------|
  | [event_data.X] | [conversion_label] | |

### Vérification
1. Ouvrir GTM Preview mode (client + server)
2. Déclencher l'event sur le site
3. Vérifier que le tag client fire
4. Vérifier que le tag server reçoit et transmet
5. Vérifier dans la plateforme destination (Google Ads, Facebook, etc.)
```

### Mode 2 — Debugger un problème

L'utilisateur décrit le problème ("mon tag de conversion Google Ads ne remonte plus").

Produire une checklist de diagnostic :
```
### 🔧 Debug — [Problème]

Checklist par ordre de probabilité :
- [ ] Le trigger fire-t-il ? (GTM Preview → Events tab)
- [ ] Le dataLayer push est-il correct ? (Console → dataLayer)
- [ ] Le tag client envoie-t-il au server container ? (Network tab → /collect?)
- [ ] Le server container reçoit-il ? (Server GTM Preview)
- [ ] Le tag server fire-t-il ? (Server GTM Preview → Tags tab)
- [ ] Les paramètres sont-ils mappés correctement ?
- [ ] Le conversion ID / label est-il bon ?
- [ ] Le domaine du server container est-il autorisé ?
- [ ] Y a-t-il un ad-blocker qui bloque côté client ?
```

### Mode 3 — Best practices GTM pour Growth Manager solo

Conseils spécifiques au setup NeedHelp :
- Naming convention : `NH_[Platform]_[EventType]_[Detail]` (ex: NH_GAds_Conv_MissionCompleted)
- Folder structure : 1 folder par plateforme (Google Ads, Facebook, GA4, Braze)
- Workspace discipline : toujours travailler dans un workspace nommé, jamais dans Default
- Versioning : publier avec des notes de version claires
- CAPI Facebook : envoyer les events server-side pour résister aux ad-blockers et améliorer le match rate

### Règles

1. **Server-side first** — les ad-blockers bloquent 20-40% des tags client-side. Le server-side est plus fiable
2. **Tester avant de publier** — toujours utiliser le Preview mode avant de publier un container
3. **1 tag = 1 job** — pas de mega-tags qui font tout. Plus facile à debugger
4. **Documenter** — noter dans un doc ce que chaque tag fait, sinon dans 6 mois c'est incompréhensible
5. **CAPI Facebook = priorité** — le match rate server-side est 20-30% meilleur, ce qui améliore directement les performances Facebook Ads

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Outils/Tracking-Events-GTM.md` — Architecture GTM SS, events existants, structures JSON Braze, statut du monitoring
2. `raw/integrated/Outils/Braze-Attributes-Events.md` — Custom events Braze côté marketplace et app mobile (pour cohérence de naming)
3. `wiki/entities/tools/gtm-server-side.md` — Page wiki GTM (signaux récents, chantiers en cours)
4. `wiki/entities/tools/google-ads.md` — Contexte conversion tracking Ads

### Écrire après avoir produit un output

- **Mettre à jour** `wiki/entities/tools/gtm-server-side.md` si un nouveau tag/event est configuré (section "Signaux récents")
- **Logguer dans la daily note** `raw/daily/YYYY-MM-DD.md` les changements de configuration GTM et le statut (en test / publié)
- Si une décision de tracking est prise (ex : basculer définitivement SS), enrichir `wiki/concepts/ads/` ou `wiki/entities/tools/gtm-server-side.md`
