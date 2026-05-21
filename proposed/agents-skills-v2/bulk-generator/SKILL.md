---
name: bulk-generator
description: >
  Executes the bulk generator workflow for NeedHelp. Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches bulk generator, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `bulk-generator` workflow or asks for a concrete NeedHelp deliverable in the `bulk generator` domain.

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

# 🏭 Bulk Generator — Execution Primitive #67

> **Problème résolu** : "créer 200 Canva par catégorie" = 200× la même action manuelle.
> Bulk-generator = **un template + un CSV = N outputs**, avec traçabilité par ligne.

---

## Usage — comment un agent l'appelle

Un agent (ex: Social-Agent) invoque bulk-generator :

```yaml
executed_tier1:
  - primitive: bulk-generator
    template_source: projects/lola-social/posts/templates/post-bricolage-rouge.canva-template-id
    data_source: projects/adele-ads/data/sujets-bricolage-2026-Q2.csv
    mapping:
      "{{service}}": csv.col_A                   # colonne A du CSV
      "{{bénéfice}}": csv.col_B
      "{{ville}}": csv.col_C
      "{{prix_moyen}}": csv.col_D
      "{{couleur_accent}}": "#E63946"            # rouge bricolage fixe
    filter:
      csv.col_E: "actif"                         # ne générer que les lignes "actif"
    output_count_expected: 47                    # N lignes après filter
    target_platform: canva (via platform-publisher)
    output_destination: projects/lola-social/posts/batch-W17-bricolage/
    naming_convention: "{{service}}_{{ville}}_W17.png"
    result:
      generated: 47
      failed: 0
      links: [ canva-xxx-001, canva-xxx-002, ... ]
```

---

## Cas d'usage typiques

### 1. Canva bulk color-coded (Social-Agent)

Tes exemples :
- **Vert** (jardinage / extérieur)
- **Rouge** (bricolage)
- **Violet** (déménagement)
- **Bleu** (autres catégories — plomberie, électricité)
- **Orange** (urgence / dépannage)

Workflow :
1. Social-Agent maintient 5 templates Canva (1 par couleur/thématique)
2. Pour chaque sprint, GT ou Social-Agent fournit un CSV/XLSX `sujets-{mois}.csv` :
   ```
   service,bénéfice,ville,prix_moyen,catégorie,statut
   Tonte de pelouse,Chez vous sous 48h,Paris,45€,vert,actif
   Montage meuble IKEA,Pro en 2h,Lyon,65€,rouge,actif
   Déménagement studio,Tout inclus,Marseille,250€,violet,actif
   ...
   ```
3. Bulk-generator lit le CSV, **groupe par couleur**, appelle le bon template pour chaque groupe
4. Pousse via Platform-publisher → Canva API : génère les designs
5. Résultat : 200 Canva prêts en 1 run, rangés dans `projects/lola-social/posts/batch-{mois}/`

### 2. Pages Sanity programmatiques (SEO-Agent)

- Template JSON Sanity type page
- CSV `villes-services-2026.csv` (colonnes : service, ville, codepostal, titre, meta_desc, H1, contenu_court, FAQ)
- Bulk-generator génère N drafts Sanity
- Platform-publisher pousse en `create_page_draft` (Tier 1 chacun, bulk_create_drafts en un seul appel)
- SEO-Agent soumet Tier 2 batch publish à GT

### 3. Variantes RSA (Ads-Agent)

- Template RSA JSON (15 titres + 4 descriptions)
- CSV avec paires `service x ville` + angles marketing
- Bulk-generator produit N RSA prêts à être importés via export-bridge (#68) dans Google Ads Editor

### 4. Emails personnalisés par segment (CRM-Agent)

- Template HTML Braze
- CSV segments avec vars personnalisées ({{prénom}}, {{catégorie_dernière_demande}}, {{ville}})
- Bulk-generator génère N versions
- Platform-publisher crée N canvas drafts Braze (1 par segment)

### 5. Posts RS adaptés par plateforme (Social-Agent)

- 1 message source + CSV format par plateforme (IG : 2200 chars + image carrée, TikTok : video + 150 chars, LinkedIn : 3000 chars + image wide)
- Bulk-generator produit N variantes optimisées par plateforme

---

## Fichiers d'entrée acceptés

| Format | Exemples | Parser |
|--------|----------|--------|
| CSV | `sujets-2026.csv` | `anthropic-skills:xlsx` ou parser Python |
| XLSX | `BP Growth Report.xlsx` | `anthropic-skills:xlsx` |
| TSV | autres exports | standard |
| JSON | arrays d'objets | natif |
| Markdown tables | tableaux dans raw/ | parser custom |

---

## Mapping — comment le template ingère les variables

### Syntax de mapping

```yaml
mapping:
  "{{variable}}": source
```

Sources supportées :
- `csv.col_X` — colonne du CSV (par index A/B/C ou par nom)
- `csv.col_name["header"]` — par nom de header
- `fixed: "valeur"` — valeur constante
- `computed: expression` — calcul simple (ex: `csv.col_prix * 1.2`)
- `conditional`:
  ```yaml
  "{{couleur}}":
    if csv.col_catégorie == "jardinage": "#2A9D8F"
    elif csv.col_catégorie == "bricolage": "#E63946"
    else: "#264653"
  ```

### Validation

Avant génération, Bulk-generator **valide** :
- Toutes les variables du template sont mappées (pas de `{{xxx}}` orphelin)
- Les colonnes CSV référencées existent
- Les contraintes (filter, output_count_expected) sont cohérentes
- Si échec validation → arrêt, rapport d'erreurs

---

## Tier de génération

| Action | Tier |
|--------|------|
| Validation template + mapping | 0 |
| Génération des N outputs en local (MD, JSON, draft content) | 0 |
| Push en draft/brouillon sur plateforme externe (via platform-publisher) | 1 |
| Publish / send en live | **2** (per-output ou batch) |

---

## Reporting — format de submission Bulk-generator

```yaml
---
primitive: bulk-generator
task_id: 2026-04-22_social-agent_canva-bulk-W17
executed_by: social-agent
produced_at: 2026-04-22T10:15:00
---

# Bulk generation report

## Input
- Template : projects/lola-social/posts/templates/post-bricolage-rouge (ID canva-template-xxx)
- Data : projects/adele-ads/data/sujets-bricolage-2026-Q2.csv (47 lignes après filter "actif")

## Output
- 47/47 générés avec succès (0 échec)
- Total tokens consommés : ~12k
- Temps d'exécution : 4 min 20 sec
- Destination : projects/lola-social/posts/batch-W17-bricolage/
- Plateforme cible : Canva (MCP canva)

## Links
1. service-tonte_paris_W17.png → canva-design-xxx-001
2. service-elagage_lyon_W17.png → canva-design-xxx-002
[...]

## Fallback activé ?
Non.

## Proposition Tier 2
- Publier les 47 sur Instagram + Facebook via social-publisher ? GT valide batch.
```

---

## ⚠️ Limites

1. **Qualité = qualité input** : si CSV mal structuré ou template flou, résultats peu fiables
2. **Pas de créativité IA** : bulk-generator remplit des placeholders, ne crée pas de nouveau contenu. Pour creative bulk, chainer avec `social-copy-generator` (#41) avant
3. **Quotas API** : Canva / Meta / etc. ont des rate limits. Bulk-generator respecte via backoff + checkpoint (peut reprendre si interrompu)
4. **Volume max** : 500 outputs par run. Au-delà, splitter en batches et laisser Pierre orchestrer
5. **Pas de push live** : toujours draft. Publication = Tier 2 séparé

---

## 🔗 Composition avec d'autres primitives

Pattern courant : `bulk-generator` → `platform-publisher` → (Tier 2) `export-bridge` si échec MCP

Exemple complet (Social-Agent bulk Canva) :
```
1. bulk-generator : génère 47 designs en local
2. platform-publisher : push vers Canva (Tier 1, tous en draft)
3a. Si MCP Canva OK : 47 designs prêts dans Canva
3b. Si MCP Canva down : fallback → export-bridge génère 47 JSONs importables manuellement
```

---

*Bulk Generator v1.0 — primitive #67 — 2026-04-17*
