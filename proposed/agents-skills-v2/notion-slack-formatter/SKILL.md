---
name: notion-slack-formatter
description: >
  ⚠️ **DEPRECATED 2026-04-29** — GT no-Notion policy. Utiliser un skill de formatage
  Slack-only (à créer si besoin) ou formater directement en sortie d'autre skill. Pour le
  formatage Notion : ne plus l'utiliser (cf memory feedback_no_notion.md). Use when the user
  asks to execute, audit, generate, prioritize, or improve work that clearly matches notion
  slack formatter, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social,
  Sanity, or orchestration workflows. Do not trigger for generic definitions, unrelated
  one-off questions, simple factual lookups, or when another more specific NeedHelp skill owns
  the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `notion-slack-formatter` workflow or asks for a concrete NeedHelp deliverable in the `notion slack formatter` domain.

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

# Notion/Slack Formatter — NeedHelp ⚠️ DEPRECATED

## Quand utiliser ce skill

Skill utilitaire — transforme un output brut d'un autre skill en format optimisé pour Notion ou Slack. Se branche en sortie de TOUS les autres skills de l'écosystème.

## Dépendances

Reçoit l'output de n'importe quel autre skill NeedHelp.

> **Outils MCP disponibles pour pousser directement** (ne pas juste afficher — agir) :
> - **Notion** : `mcp__15a880cf-e345-4764-9508-4f14eb334470__notion-create-pages` pour créer, `notion-update-page` pour modifier, `notion-fetch` pour lire une page existante.
> - **Slack** : `mcp__6533521f-f004-4685-b339-f4ea733c0dee__slack_send_message` pour envoyer, `slack_send_message_draft` pour préparer sans envoyer. Demander confirmation avant d'envoyer dans un channel public.
> - **Flux à suivre** : générer le formatage → montrer l'aperçu → demander confirmation → pousser via MCP.

## Instructions

### Mode Notion

#### Principes de formatage Notion
- **Page title** : clair, daté, identifiable. Ex: "Weekly Growth Recap — S14 2026"
- **Icon** : emoji pertinent (📊 pour les rapports, 🧪 pour les expérimentations, 🏪 pour la marketplace)
- **Callouts** pour les alertes et insights :
  - 🔴 `> ⚠️ **ALERTE** : [texte]` → callout rouge pour les problèmes critiques
  - 🟡 `> 👀 **ATTENTION** : [texte]` → callout jaune pour les sujets à surveiller
  - 🟢 `> ✅ **BIEN** : [texte]` → callout vert pour les bonnes nouvelles
  - 💡 `> 💡 **INSIGHT** : [texte]` → callout pour les observations clés
- **Toggles** pour les détails (garder la page scannable) :
  - `▸ Détail par catégorie` → contenu caché par défaut
  - `▸ Méthodologie` → contenu caché
  - `▸ Données brutes` → contenu caché
- **Tableaux** : format markdown standard (Notion convertit automatiquement)
- **Dividers** : `---` entre chaque section majeure
- **Tags de statut** : 🟢 En cours | 🟡 À surveiller | 🔴 Action requise | ✅ Complété
- **Liens internes** : `[Lien vers le test X](url)` pour les références croisées entre pages

#### Templates Notion par skill source

**Weekly Growth Recap → Notion** :
```
# 📊 Weekly Growth Recap — S[X] [Année]

> 🎯 **North Star** : [Métrique] — [Valeur] ([Delta])

---
## Highlights
> ✅ [Highlight 1]
> ✅ [Highlight 2]

## Alertes
> ⚠️ [Alerte 1]

---
## 💰 Ads
[Tableau performance]

▸ Détail par campagne
[Contenu toggle]

---
## 🏪 Marketplace
[Tableau santé]

▸ Détail par catégorie
[Contenu toggle]

---
## ✅ Actions semaine prochaine
- [ ] [Action 1] — @[Owner]
- [ ] [Action 2] — @[Owner]
```

**Experiment Designer → Notion** :
```
# 🧪 [Nom du test]
**Statut** : 🟡 En préparation | **Priorité** : Haute | **Owner** : @[Nom]

## Hypothèse
> SI [X] ALORS [Y] DE [Z] PARCE QUE [W]

## Design
[Tableau métriques + design]

## Checklist
- [ ] Valider l'hypothèse
- [ ] Préparer le variant
- [ ] Configurer le tracking
- [ ] Lancer
- [ ] Review intermédiaire J+[X]
- [ ] Analyse finale J+[X]
```

### Mode Slack

#### Principes de formatage Slack
- **Max 2000 caractères** par message principal. Au-delà → découper en thread
- **Bold** : `*texte*` pour les titres et chiffres clés
- **Italique** : `_texte_` pour les commentaires et contexte
- **Code** : `` `valeur` `` pour les métriques précises
- **Bloc quote** : `>` pour les sections importantes
- **Emojis** : utiliser avec parcimonie mais efficacement :
  - 📊 Rapports | 📈 En hausse | 📉 En baisse | 🎯 Objectif
  - ✅ Action complétée | ⚠️ Alerte | 🔴 Critique | 🟢 OK
  - 💰 Revenue | 🏪 Marketplace | 📧 Email | 🔍 Ads
- **Pas de tableaux** — Slack les rend très mal. Utiliser des listes alignées ou du texte structuré
- **Liens** : `<url|texte visible>`
- **Mentions** : `@channel` pour les alertes critiques, `@nom` pour les actions assignées

#### Templates Slack par skill source

**Weekly Recap → Slack (message principal)** :
```
📊 *Weekly Recap — S[X]*

🎯 *North Star* : `[Valeur]` ([Delta])

*Highlights*
✅ [Highlight 1]
✅ [Highlight 2]
✅ [Highlight 3]

*Alertes*
⚠️ [Alerte 1]
🔴 [Alerte 2 si critique]

*Actions cette semaine*
→ [Action 1] — @[owner]
→ [Action 2] — @[owner]

_Rapport complet : <url_notion|voir dans Notion>_
```

**Marketplace Health Alert → Slack** :
```
🏪 *Alerte Marketplace*

🔴 Fill rate *[catégorie]* à *[ville]* : `[X]%` (seuil : 40%)
_En baisse de [X] points vs semaine dernière_

> 💡 *Cause probable* : [explication courte]
> ✅ *Action recommandée* : [action + owner]

_Diagnostic complet : <url_notion|voir le rapport>_
```

**Experiment Result → Slack** :
```
🧪 *Résultat test : [Nom]*

[🟢 SHIP / 🔴 KILL / 🟡 CONTINUER]

Lift : `+[X]%` | p-value : `[X]` | Durée : [X] semaines
> [1 phrase d'interprétation]

_Analyse complète : <url_notion|voir dans Notion>_
```

### Mode adaptation par audience

| Audience | Notion | Slack |
|----------|--------|-------|
| **Exec / Board** | Page synthétique, 1 écran, callouts visuels, pas de détail technique | 5 lignes max, North Star + 2 highlights + 1 alerte |
| **Growth team** | Page complète avec toggles pour les détails, checklists d'actions | Message complet + thread pour les détails par section |
| **Prestataire / CS** | Page orientée action, pas de jargon growth, focus sur les cas concrets | Message simple avec les actions à prendre |

### Règles

1. **Notion = complet, Slack = condensé** — le Slack doit donner envie de cliquer sur le lien Notion, pas remplacer le rapport
2. **Slack = max 1 écran mobile** — si ça scroll, c'est trop long. Couper dans un thread
3. **Toujours inclure un lien Notion** — le message Slack pointe vers le document complet
4. **Le format suit le contenu** — ne pas sur-formater. Un résultat simple mérite un message simple
5. **Cohérence des emojis** — toujours le même emoji pour la même catégorie d'info (📊 = rapport, 🔴 = alerte, ✅ = action)
6. **Adapter à l'audience** — un message pour le CEO et un message pour l'équipe ops ne doivent pas avoir le même niveau de détail

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `wiki/SCHEMA.md` — Comprendre la structure du wiki pour les liens internes Notion
2. `wiki/index.md` — Catalogue maître pour référencer les bonnes pages
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Ton et style pour adapter la formulation Notion/Slack

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger skill source formaté, audience destination, platform (Notion/Slack), URL Notion générée
- **No new files** — Ce skill transforme des outputs existants (ne crée pas de nouveaux contenus, juste du formatage)
