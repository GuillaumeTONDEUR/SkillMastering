---
name: morning-workflow
description: >
  Méta-orchestrateur matinal one-click. Enchaîne en SESSION Codex VIVANTE (pas en sub-process)
  la séquence Sophie prefill → Michel morning → Pierre portfolio gate → Jacqueline weekly +
  Diane weekly (lundi seulement) → Jean executive → Sophie cleanup. Déclenché manuellement par
  GT à l'ouverture du PC le matin (pas de cron, c'est lui qui décide). Invoquable via slash
  command `/morning-workflow` dans Codex OU via raccourci bureau `morning.bat` qui lance
  `Codex.exe "/morning-workflow"`. Use when the user asks to execute, audit, generate,
  prioritize, or improve work that clearly matches morning workflow, especially NeedHelp
  growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not
  trigger for generic definitions, unrelated one-off questions, simple factual lookups, or
  when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `morning-workflow` workflow or asks for a concrete NeedHelp deliverable in the `morning workflow` domain.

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

# 🌅 Morning workflow — Méta-agent matinal

## Pourquoi ce skill

GT n'allume pas son PC à 7h45. Les scheduled tasks fixes (Sophie 7h45, Michel 8h, Pierre 9h, Jacqueline 8h30) tournent dans le vide ou sont manquées.

**Ce skill** = enchaîne toute la matinée en 1 commande, déclenchée **quand GT décide** (généralement quand il ouvre son PC), en session Codex vivante (pas de sub-process orphan).

**Origine** : extrait de `MorningWorkflowCard.tsx::buildMorningPrompt(date, monday)` du cockpit Tauri (archivé 27/04). Le pattern est validé — la 1ère exécution réussie le 27/04 a produit 7 outputs MD dans `orchestrators/sophie-input/morning-runs/2026-04-27_*.md` en ~10 min.

## Comment l'utiliser

### Méthode 1 — Slash command (session active)
Ouvre une session Codex (ex: dans le terminal `Codex` depuis `D:\Codex`), tape :
```
/morning-workflow
```
Codex lit ce skill, exécute la séquence, te rend un récap final.

### Méthode 2 — Raccourci bureau Windows
Double-clique sur **🌅 Morning.bat** sur ton bureau (copie de `D:\Codex\scripts\morning.bat`).
Ça lance `Codex.exe "/morning-workflow"` automatiquement dans une fenêtre cmd.
Quand fini, la fenêtre reste ouverte pour que tu lises le récap.

## Séquence (5 étapes hors lundi, 7 le lundi)

> **Pour chaque étape** : lis le SKILL.md référencé + exécute pour la date du jour. Output 1 ligne de résumé par fichier produit/modifié.

### 1. Sophie prefill
- **Skill** : `needhelp-skills/00-sophie/SKILL.md` (sophie-daily-prefill)
- **Mission** : Scan Gmail/Slack + signaux nuit. Vérifie ce qui a été fait/pas fait J-1, J-2, J-3 (lecture des dernières daily notes pour catch-up). Pré-remplis `raw/daily/{date}.md` zone top (todo aujourd'hui) avec items reportés.
- **Output** : `orchestrators/sophie-input/morning-runs/{date}_sophie-prefill.md`
- **MCP requis (OBLIGATOIRES — ne pas skip)** :
  - **Gmail** : `mcp__7584d93d-...__search_threads` (query type `newer_than:1d` + filtres `is:unread`, `is:starred`) puis `get_thread` pour les threads pertinents.
  - **Slack** : `mcp__6533521f-...__slack_search_channels` pour trouver les canaux growth, puis `slack_read_channel` (oldest = timestamp 27/04 19h) + `slack_search_public` query "after:YYYY-MM-DD" sur mots-clés growth/ads/seo/nh.
  - ❌ **MCP Notion** : NE PAS UTILISER (cf memory feedback_no_notion.md, GT no-Notion policy 2026-04-29). Le vault est la base de connaissance unique.
  - Si un MCP échoue → marquer `status: partial` dans le frontmatter et lister la source manquante. NE PAS prétendre "pas d'accès" sans vérifier.

### 2. Michel morning
- **Skill** : `needhelp-skills/48-michel/SKILL.md` (routine michel-morning)
- **Mission** : archi-doc sync (AGENTS.md + INDEX.md), vault-sync. **NE LANCE PAS** cron-doctor ni insights-miner (archived 2026-04-28).
- **Output** : `orchestrators/sophie-input/morning-runs/{date}_michel-morning.md`

### 3. Pierre portfolio gate
- **Skill** : `needhelp-skills/25-pierre/SKILL.md`
- **Mission** : Bras droit growth de Jean. Ne dispatche pas le quotidien. Vérifie collisions entre roadmaps growth, blockers >48h, décisions Tier 2 transverses et decision packs à remonter à Jean.
- **Output** : `orchestrators/sophie-input/morning-runs/{date}_pierre-gate.md`

### 4. Jacqueline weekly *(LUNDI SEULEMENT)*
- **Skills** : `needhelp-skills/pureplayer-team/01-data-sentinel/SKILL.md` + `pureplayer-team/03-billing-guard/SKILL.md`
- **Mission** : data-sentinel + billing-guard si données dispo.
- **Output** : `orchestrators/sophie-input/morning-runs/{date}_jacqueline-monday.md` + `projects/jacqueline-pureplayer/alerts/billing-alert-{date}.md`

### 5. Diane weekly *(LUNDI SEULEMENT)*
- **Skill** : `needhelp-skills/75-cockpit-data-feeder/SKILL.md`
- **Mission** : Produire `weekly-recap-S{N}-2026.md` `status: production` + adele-view + alertes anomalies via skill #76 kpi-source-validator.
- **Output** : `orchestrators/sophie-input/morning-runs/{date}_diane-monday.md` + `projects/diane-data/analyses/weekly-recap-S{N}-2026.md`

### 6. Jean executive
- **Skill** : `needhelp-skills/00-jean/SKILL.md`
- **Mission** : Consolide les outputs précédents en un executive-brief. Top 5 priorités GT du jour + décisions à trancher.
- **Output** : `orchestrators/jean-mom/daily-executive/{date}_executive-brief.md`

### 7. Sophie cleanup
- **Skill** : `needhelp-skills/00-sophie/SKILL.md` (mode cleanup)
- **Mission** : Reformat `raw/daily/{date}.md` en 3 zones strictes (top todo `- [ ]` / milieu live / bas log). **Préserve les annotations GT inviolables**, dont la syntaxe courte `@gt skip`, `@gt done`, `@gt connect`, `@gt legacy`, `@gt delete?`, `@agent-name instruction`.
- **Output** : `orchestrators/sophie-input/morning-runs/{date}_sophie-cleanup.md` + `raw/daily/{date}.md` reformaté

## Format des outputs morning-runs

Chaque étape produit un fichier `orchestrators/sophie-input/morning-runs/{date}_{step_id}.md` avec frontmatter strict :

```yaml
---
step_id: sophie-prefill | michel-morning | pierre-gate | jacqueline-monday | diane-monday | jean-executive | sophie-cleanup
step_label: <description courte>
date: YYYY-MM-DD
executed_by: Codex-session
executed_at: ISO8601
status: completed | partial | failed
wiki_citations:
  - <wikilink obligatoire>
---
```

Sections recommandées dans le body :
- `## ✅ Constat` — état actuel
- `## 📋 Items` — ce qui a été fait/identifié (table ou liste)
- `## 🔔 Annotations` — annotations GT préservées
- `## 📂 Output` — paths fichiers produits
- `## 🌐 Wiki citation` — wikilink BRIDGE rule

## Récap final attendu

À la fin, je rends un récap court :
- 1 ligne par étape : agent + status + 1 insight clé + path output
- Top 3 décisions GT à trancher (extrait de Jean executive)
- Si étape `partial` ou `failed` : flag rouge + raison

## Wiki citation obligatoire (BRIDGE rule)

À chaque étape : citer ≥1 page wiki dans le frontmatter `wiki_citations:`. Cf [memory/feedback_wiki_query_bridge.md] : memory minimaliste + wiki riche → toute production growth/strategy/system query le wiki en amont, cite ≥1 page en aval.

## ✅ Accès MCP — RÈGLE CRITIQUE (corrigée 2026-04-28, mise à jour 2026-04-29)

**Les 2 MCP Gmail / Slack sont chargés dans la session Codex mais sont des `deferred tools`** (visibles uniquement par nom dans le system-reminder initial). Pour les appeler, il faut d'abord les charger via `ToolSearch` avec query `select:<nom_complet_outil>` (cf liste exacte dans la section Sophie prefill ci-dessus).

⚠️ **MCP Notion désactivé 2026-04-29** : GT no-Notion policy. Le MCP est techniquement disponible mais NE PAS l'utiliser. Vault = base de connaissance unique.

⚠️ **Erreur historique à NE PAS reproduire** : le run 28/04 v1 a prétendu "pas d'accès Gmail/Slack temps réel" sans vérifier — biais dû à une vieille ligne "Limitations" dans ce SKILL et au pattern du run 27/04. **Toujours tester d'abord, échouer ensuite si vraiment KO**. Si un MCP retourne une erreur → la consigner explicitement dans l'output et marquer `status: partial`.

## Limitations connues (réelles)

1. **Pas de scheduled** : ce skill se déclenche QUE manuellement (par design). Si GT veut une exec auto chaque matin → ajouter un Windows Task Scheduler qui lance `morning.bat` à heure fixe.
2. **Coût tokens** : ~15-25k tokens par exécution complète (avec scans MCP réels). Beaucoup moins que les 100-200k précédents en sub-process orphans.
3. **MCP Slack** : nécessite de connaître les IDs de canaux growth — utiliser `slack_search_channels` au premier run pour les découvrir, puis hardcoder dans la mémoire de la session.

## Historique

- **2026-04-27 17h** : skill créé après abandon cockpit Tauri (cf `wiki/concepts/system/cockpit-tauri-retro.md`)
- **2026-04-27 14h** : 1ère exec réussie via prompt copy-paste depuis cockpit (7 outputs MD produits, ~10 min total)
- **2026-04-28 08:30** : v1 (skipped MCP) déprécié + v2 lancé avec scans Gmail/Slack/Notion réels après correction GT. Patch SKILL pour rendre MCP obligatoires.
- **2026-04-29** : Notion désactivé (GT no-Notion policy). Sophie scan = Gmail + Slack uniquement. SKILL #50 ads-morning-briefing + #24 notion-slack-formatter marqués deprecated. Cron pierre-ads-agent-morning archivé.

---

_Skill #00 morning-workflow v1.0 — invoquable via `/morning-workflow` ou `morning.bat`. Mémoire structurée du cockpit, format final pour agents séquence matinale._
