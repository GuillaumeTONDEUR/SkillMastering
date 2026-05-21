---
name: postage-cluster-analyzer
description: >
  Analyse comparative YoY (Q1 + Mars) d'un export postage NeedHelp par cluster de partners
  (B2C / B2B2C / Pureplayer / all) ET par plateforme (FR / INTL / consolidé). Déclencher quand
  l'utilisateur fournit un export "analyse des besoins posté par mois par partner par
  prestation" (ou similaire), demande "analyse YoY par cluster", "B2B2C vs B2C", "analyse
  Pureplayer", "top 50 gainers/losers partners", "compare Q1 YoY", "performance par canal
  retail", "split FR vs international", "analyse par plateforme", ou dépose... Use when the
  user asks to execute, audit, generate, prioritize, or improve work that clearly matches
  postage cluster analyzer, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `postage-cluster-analyzer` workflow or asks for a concrete NeedHelp deliverable in the `postage cluster analyzer` domain.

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

# Postage Cluster Analyzer

Analyse Year-over-Year d'un export postage NeedHelp, ventilée par cluster de partners.

## Vault Integration

Lire au démarrage :
- `raw/integrated/partners-segmentation-referentiel.md` — classification partners (B2C / B2B2C / B2B / Pureplayer)
- `wiki/sources/2026-04-15_yoy-b2c-q1-mars.md` — format de référence (B2C Q1/Mars YoY)

Écrire les outputs dans :
- `projects/diane-data/analyses/YoY_<CLUSTER>_<PLATFORM_TAG>_Q1_Mars_<YYYY-MM-DD>.md`
  - `<PLATFORM_TAG>` = `FR`, `INTL`, `CONSO` (ou `BE`/`CH`/`GB`/`NL` si un pays précis)
- `projects/diane-data/analyses/pdf/YoY_<CLUSTER>_<PLATFORM_TAG>_VP_<YYYY-MM-DD>.pdf` (si PDF VP-style demandé)

Après génération, proposer à l'utilisateur l'ingest wiki via `second-brain-ingest`.

## Input attendu

CSV avec les colonnes exactes :

```
Posted At, Prestation Name, Partner Name, Platform ID,
Distinct values of Nb Job Published,
Distinct values of Nb Job Paid,
Sum of Ca Net
```

- `Posted At` au format `"January, 2025"` (anglais)
- Données mensuelles sur au minimum 13 mois pour permettre un YoY

## Classification des partners

**B2C** (canaux d'acquisition / leads — growth-contrôlables) :
```
googleads, GoogleAdsBrand, GoogleAds Competitor, bingads, facebookads,
Affilae, Affiliation - Kwanko, marketingauto, newsletter,
Blog, Blogs forums, Media & Presse, Réseaux Sociaux, Pinterest, Tiktok,
Recherches Google, Autre, SAV, Metro, Playstore, Applestore,
jooble, jobijoba, neuvoo, jechange, influenceur, Maif, Trustpilot
```

**B2B2C** (retail & marketplaces physiques) :
```
IKEA, Castorama (+PL), Brico Dépôt, Brico.be, Mr Bricolage,
Conforama, Jumbo, Maisons du Monde, Lapeyre, But, alinéa,
Screwfix, Topps Tiles, Tradepoint, bandQ,
Trusk, E2G, Crack, Cuisine and Cie, Cuisinella, Darty, Truffaut,
Franprix, MiraklConfo, Engie, Hosman, Kitchen Kit, Orus
```

**B2B** (contrats pro — hors scope acquisition) :
```
Business, Homepilot, HostnFly, GuestReady, SmartRenting
```

**Pureplayer** (affiliés / e-commerçants spécialisés) :
> Tout partner qui n'entre dans aucune des 3 catégories ci-dessus.
> Exemples : Silumen, Silamp, MyPoele, Domomat, Fenetre24, Cora, CôtéStore,
> LmcOuvertures, Matelpro, Mobistoxx, HappyBois, neo10, Alsol, MyBarbecue,
> Woodupp, Factory Direct, GD Menuiseries, Studio Couleur, Maison Aubertin,
> Cuisibane, Easy Cuisine, Manor, AliExpress, etc.

## Scripts à exécuter

### 1. Analyse MD (obligatoire)

`/sessions/friendly-eloquent-babbage/scripts/cluster_yoy_analysis.py`

```bash
python scripts/cluster_yoy_analysis.py <input.csv> \
  --cluster <b2c|b2b2c|pureplayer|all> \
  --platform <fr|intl|all|FR|BE|CH|GB|NL> \
  --top 50
```

- `--platform fr` : uniquement Platform ID = FR
- `--platform intl` : Platform ID ∈ {BE, CH, GB, NL}
- `--platform all` : consolidé (FR + INTL), avec ventilation géographique incluse dans le rapport
- `--platform BE` (ou CH/GB/NL) : un seul pays

### 2. Génération PDF VP-style (optionnel)

`/sessions/friendly-eloquent-babbage/scripts/analysis_to_pdf.py`

```bash
python scripts/analysis_to_pdf.py <input.csv> \
  --cluster <b2c|b2b2c|pureplayer> \
  --platform <fr|intl|all> \
  --top-main 10 \
  --top-annex 50
```

Produit un PDF « mode VP » :
- Page de garde + executive summary
- Cards KPIs Q1 & Mars + graphiques (barres comparatives, évolution mensuelle, donut géographique)
- Top 10 dans le corps (partners croissance/baisse, CA Net croissance/baisse, prestations croissance/baisse)
- Top 50 en annexe (mêmes dimensions)
- Toutes les lignes portent le label **Statut** (🆕 🚀 📈 ➡️ 📉 🔴 ❌)

Dépendances : `weasyprint`, `matplotlib`, `markdown`, `pandas` (installables via pip).

## Statut (colonne obligatoire dans chaque tableau movers)

Chaque ligne des tableaux Top 50 doit inclure une colonne **Statut** avec un label iconique pour lecture rapide :

| Label | Seuil |
|---|---|
| 🆕 Nouveau | Valeur précédente = 0 ET valeur actuelle > 0 |
| 🚀 Forte croissance | Δ% ≥ +25% |
| 📈 Croissance | +5% ≤ Δ% < +25% |
| ➡️ Stable | -5% < Δ% < +5% |
| 📉 Baisse | -25% < Δ% ≤ -5% |
| 🔴 Forte baisse | Δ% ≤ -25% |
| ❌ Disparu | Valeur précédente > 0 ET valeur actuelle = 0 |
| — | Δ% non calculable (NaN / infini) |

Cette colonne est générée automatiquement par `classify_status()` dans le script.

## Structure de rapport attendue

```markdown
# Analyse YoY <CLUSTER> — Q1 + Mars 2026

## 📌 Périmètre
- Cluster : <CLUSTER> — N partners distincts
- Poids sur total marketplace : X% publications · Y% CA Net
- Comparaisons : Q1 2026 vs Q1 2025 · Mars 2026 vs Mars 2025
- Top N : 50

## 📊 KPIs Q1 2026 vs Q1 2025
| Métrique | Q1 2025 | Q1 2026 | Δ abs | Δ % |
— publications, jobs payés, taux conversion, CA Net, CA/publication

## 📊 KPIs Mars 2026 vs Mars 2025
— mêmes métriques

## 🚀 Top 50 Partners en CROISSANCE — Q1 YoY (publications)
(colonnes : Partner, 2025, 2026, Δ abs, Δ %, **Statut**)
## 📉 Top 50 Partners en BAISSE — Q1 YoY (publications)
(colonnes : Partner, 2025, 2026, Δ abs, Δ %, **Statut**)
## 🚀 Top 50 Prestations en CROISSANCE — Q1 YoY (publications)
## 📉 Top 50 Prestations en BAISSE — Q1 YoY (publications)
## 💰 Top 50 Prestations en CROISSANCE — Jobs payés Q1 YoY
## 💸 Top 50 Prestations en BAISSE — Jobs payés Q1 YoY
## 💶 Top 50 Partners en CROISSANCE — CA Net Q1 YoY
## 📉 Top 50 Partners en BAISSE — CA Net Q1 YoY
## 💶 Top 50 Prestations en CROISSANCE — CA Net Q1 YoY
## 📉 Top 50 Prestations en BAISSE — CA Net Q1 YoY
## 🚀 Top 50 Partners en CROISSANCE — Mars YoY (publications)
## 📉 Top 50 Partners en BAISSE — Mars YoY (publications)
## 🚀 Top 50 Prestations en CROISSANCE — Mars YoY (publications)
## 📉 Top 50 Prestations en BAISSE — Mars YoY (publications)

## 📂 Inventaire complet des partners
(Tableau tous les partners du cluster avec pub/paid/conv/CA cumul 16 mois)
```

## Après génération — commentaire analytique obligatoire

Après le rapport brut, ajouter une section **synthèse analytique 5 paragraphes** qui répond à :

1. **Santé globale du cluster** — le cluster croît ou recule ? De combien ? Sur quelles dimensions (volume, CVR, panier) ?
2. **Gagnants structurels** — quels partners/prestations portent la croissance ? Cohérence business (nouveaux deals, nouvelles verticales) ?
3. **Perdants structurels** — quels partners/prestations décrochent ? Pourquoi (cannibalisation, maturité catalogue, supply issue) ?
4. **Changement catalogue** — quelles prestations apparaissent en 2026 mais pas en 2025 (ex : `kitchen-furniture-assembly`, `outdoor-furniture-assembly`) ? Signal d'expansion catalogue ?
5. **Recommandations NeedHelp** — 3-5 actions concrètes (scaler, investiguer, couper) adossées aux chiffres du rapport.

## Limites à rappeler dans le rapport

- **Avril 2026 partiel** (selon date de génération) — ne pas interpréter comme un mois complet
- **Rows avec Partner Name = NaN** exclues automatiquement (volume non-attribué, ~25% du total — à mentionner si cluster = `all`)
- **Pas de cross-check CAC/ROAS** — ce rapport est strictement volumétrique et revenu, pas unit economics
- **Classification partners maintenue dans le script** — en cas de nouveau partner non listé, il tombe par défaut en Pureplayer. Alerter GT si partner stratégique non classé.

## Workflow complet

1. Recevoir le CSV (upload ou chemin)
2. Exécuter l'analyse MD pour chaque combinaison cluster × plateforme pertinente :
   - Base : `b2c`, `b2b2c`, `pureplayer` × `fr` / `intl` / `all` (9 runs max)
   - Minimum utile : `all` (CONSO) pour chaque cluster, +`fr` et `intl` si l'utilisateur veut voir la dynamique géographique
3. Rédiger la synthèse analytique de chaque rapport (5 paragraphes)
4. Produire en complément un **rapport de comparaison cross-cluster** qui met côte à côte les KPIs des 3 clusters (utiliser la version CONSO pour la comparaison de référence)
5. Si l'utilisateur souhaite un livrable direction : générer les PDF VP-style via `scripts/analysis_to_pdf.py`
6. Proposer l'ingest wiki (sources + synthèse cross-cluster)

**Note plateforme** : le Pureplayer est ≈100% FR (quasi aucune activité INTL). Ne pas gaspiller de runs sur `pureplayer --platform intl` sauf demande explicite. Le B2B2C a en revanche une dynamique INTL significative à isoler.

## Liens wiki

- [[wiki/sources/2026-04-15_yoy-b2c-q1-mars]] — format de référence B2C
- [[wiki/sources/2026-04-15_postage-analysis-b2c-16mois]] — série mensuelle B2C
- [[wiki/synthesis/google-ads-q1-2026-audit]] — synthèse Q1 2026 triangulée
- [[raw/integrated/partners-segmentation-referentiel]] — référentiel partners
