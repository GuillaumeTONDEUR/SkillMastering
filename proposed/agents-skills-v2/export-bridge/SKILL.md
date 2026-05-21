---
name: export-bridge
description: >
  Executes the export bridge workflow for NeedHelp. Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches export bridge, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `export-bridge` workflow or asks for a concrete NeedHelp deliverable in the `export bridge` domain.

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

# 🌉 Export Bridge — Execution Primitive #68

> **Problème résolu** : quand l'MCP ne fonctionne pas (Braze en panne) ou n'existe pas (Google Ads Editor n'a pas de MCP), l'agent génère un **fichier d'import** prêt pour upload manuel. Le travail de l'agent n'est pas perdu, juste la poussée est différée.

---

## Usage — comment un agent l'appelle

```yaml
executed_tier1:
  - primitive: export-bridge
    target_platform: google-ads-editor
    action: generate_campaign_bulk_csv
    source_data: projects/adele-ads/decisions/2026-04-22_campaign-changes.md
    output_file: raw/outputs/ads-import/2026-04-22_google-ads-bulk.csv
    format_version: "Google Ads Editor v2024.11"
    rows_count: 127
    validation_status: "OK — schema respecté"
    instructions: "Ouvrir Google Ads Editor → File → Import → Select file → Review → Post"
```

---

## Plateformes supportées (v1.0)

### 🎯 Google Ads Editor (bulk CSV)
Format : CSV avec colonnes spécifiques Google Ads Editor.
Actions supportées :
- `generate_campaign_bulk_csv` — création/modif campagnes
- `generate_keyword_bulk_csv` — ajout keywords avec match types
- `generate_negative_keyword_csv` — KW négatifs (list + campaign-level)
- `generate_rsa_bulk_csv` — annonces RSA (15 titres / 4 desc)
- `generate_ad_extension_csv` — extensions (sitelinks, callouts, structured snippets)

Sortie : `raw/outputs/ads-import/YYYY-MM-DD_{action}.csv`
Instructions GT : Ouvrir Google Ads Editor → File → Import → Sélectionner fichier → Review → Post.

### 📱 Meta Ads Manager (bulk CSV)
Format : Facebook Bulk CSV (1 row per ad).
Actions supportées :
- `generate_campaign_structure_csv`
- `generate_adset_bulk_csv`
- `generate_ad_creative_csv`
- `generate_custom_audience_csv`

Sortie : `raw/outputs/meta-ads-import/`
Instructions : Meta Ads Manager → Bulk Import → Upload CSV.

### 🎨 Canva (batch import)
Canva a une API ("Canva Connect") mais pas partout dispo. Fallback :
- `generate_canva_batch_brief` — un fichier MD listant les designs à créer manuellement (template + variables) que GT/designer importe un par un dans Canva.

### 🌐 Sanity (batch JSON)
- `generate_sanity_ndjson` — format NDJSON pour Sanity CLI `sanity dataset import`
- `generate_sanity_patch_batch` — fichier JSON de patches pour un lot de documents
- `generate_hreflang_mutations` — pour pages internationales

Sortie : `raw/outputs/sanity-import/`
Instructions : `sanity dataset import {file} production` via CLI côté tech.

### 📧 Braze (import subscribers / segments / canvases)
- `generate_subscriber_csv` — import users avec custom attributes
- `generate_segment_definition_json` — export de définition segment
- `generate_email_template_html` — HTML prêt pour import manuel Braze UI

Sortie : `raw/outputs/braze-import/`
Particulièrement utile : **MCP Braze en panne sur PC nomade** → cette primitive prend le relais.

### 💳 Stripe (CSV export/import)
- `generate_customer_csv` — pour modifs bulk (si autorisé)
- `generate_refund_batch_csv` — si bulk refund nécessaire

⚠️ Tier 2 strict — ne jamais auto-action Stripe.

### 🔍 Search Console / Sitemaps
- `generate_sitemap_xml` — sitemap XML pour soumission SC
- `generate_url_inspection_batch` — liste d'URLs à faire inspecter

### 📊 BigQuery / Metabase
- `generate_sql_export` — query Metabase → CSV résultat
- `generate_metabase_card_definition` — JSON pour création card

### 📑 Notion (DB import)
- `generate_notion_csv_import` — CSV pour import dans Notion DB

---

## Format des fichiers d'import — validations

Chaque format a son schema strict. Export-bridge **valide** avant de produire le fichier :

### Validation Google Ads Editor CSV
- Colonnes exactes et dans le bon ordre
- Format date `MM/DD/YYYY` (US)
- Encodages UTF-8 + BOM
- Colonne "Action" valide : Add / Edit / Remove / Pause

### Validation Meta Bulk CSV
- Colonnes minimales requises (Campaign Name, Budget, Status, etc.)
- Format monnaies EUR
- Limite 10k rows/file (Meta limit)

### Validation Sanity NDJSON
- 1 ligne JSON par document
- `_type` présent et cohérent avec schema
- `_id` unique si update, absent si create

**En cas d'échec validation** → export-bridge arrête, flag les erreurs dans la submission de l'agent appelant.

---

## Intégration avec les rituels

- **Data-sensible seuil 18** : si l'export contient des chiffres business (budgets, audiences), respecter règles conversion 7j + accuracy ×1.5
- **Peer Review (B)** : export destiné à import prod = Tier 2 = peer review avant export (valider le CSV avant qu'il parte)
- **Rollback** : si GT importe puis refuse, chaque fichier doit avoir une "undo instruction" (ex: pour Google Ads bulk, revert = import du CSV "état précédent" généré simultanément)

---

## Structure de submission export-bridge

```yaml
---
primitive: export-bridge
task_id: 2026-04-22_ads-agent_bulk-negative-keywords
executed_by: ads-agent
produced_at: 2026-04-22T11:30:00
---

# Export bridge report

## Input
- Source : projects/adele-ads/decisions/2026-04-22_negative-keywords.md
- 87 keywords négatifs identifiés sur 3 campagnes

## Output
- Fichier : raw/outputs/ads-import/2026-04-22_negative-kw-bulk.csv
- Format : Google Ads Editor v2024.11 bulk CSV
- Lignes : 87
- Validation : OK (schema respecté)

## Instructions GT
1. Ouvrir Google Ads Editor
2. File → Open Account → needhelp.com
3. File → Import → From File → sélectionner raw/outputs/ads-import/2026-04-22_negative-kw-bulk.csv
4. Review changes dans la UI
5. Post (Ctrl+Shift+P)

## Fichier de rollback (généré en parallèle)
- raw/outputs/ads-import/2026-04-22_negative-kw-bulk_ROLLBACK.csv
- Usage : importer ce fichier pour annuler la modification

## Tier 2 — validation GT
[ ] Je valide, j'importe dans Google Ads Editor aujourd'hui
[ ] Je refuse — export-bridge peut supprimer les fichiers générés
```

---

## Rollback systématique

Pour chaque export d'import, Export-bridge génère **en parallèle** un fichier d'undo qui, importé, revert la modification. Cela résout :
- GT importe puis refuse → GT importe le ROLLBACK
- Ads Editor a un bug → revenir en arrière sans re-déduire à la main

Exceptions (pas de rollback auto possible) :
- Delete ads (ne peut pas "undelete") → utiliser "Pause" au lieu de Delete dans les exports
- Budget change : ROLLBACK contient le budget précédent

---

## ⚠️ Limites

1. **Ne pousse pas** : export-bridge produit des fichiers, GT/équipe tech fait l'import
2. **Validation imparfaite** : certains formats plateformes évoluent (Meta change CSV schema 2-3×/an). Export-bridge doit être maintenu via E method-freshness
3. **Pas de tracking post-import** : une fois le fichier produit, export-bridge ne sait pas si GT l'a importé ou pas (sauf si GT confirme dans daily note)
4. **Pas de résolution de conflits** : si le fichier d'import entre en conflit avec des changements live faits entre la génération et l'import, Google Ads Editor gère (Export-bridge juste flag "file is X hours old, verify")

---

## Priorités de développement

v1.0 (now) : Google Ads Editor + Meta Ads + Braze + Sanity (les 4 plateformes prioritaires)
v1.1 : Canva batch brief + Notion + SC sitemap
v1.2 : TikTok Ads bulk + LinkedIn Ads
v1.3 : Stripe + BigQuery exports

---

*Export Bridge v1.0 — primitive #68 — 2026-04-17*
