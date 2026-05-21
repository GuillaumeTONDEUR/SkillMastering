---
name: postage-yoy-pipeline
description: >
  Orchestrateur end-to-end d'une analyse postage YoY — prend un CSV d'export postage NeedHelp
  et produit, en une seule chaîne, les rapports MD par cluster × plateforme + les PDF VP-style
  (graphiques, Top 10 corps, Top 50 annexe) prêts pour un VP. Déclencher quand l'utilisateur
  dit "pipeline analyse postage", "fais-moi le pack complet", "analyse complète + PDF pour le
  boss", "du CSV jusqu'au PDF", "mode VP sur le postage", "livrable direction postage",
  "orchestrer analyse YoY", ou dépose un CSV avec colonnes Posted... Use when the user asks to
  execute, audit, generate, prioritize, or improve work that clearly matches postage yoy
  pipeline, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `postage-yoy-pipeline` workflow or asks for a concrete NeedHelp deliverable in the `postage yoy pipeline` domain.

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

# Postage YoY Pipeline — Orchestrateur

Ce skill enchaîne automatiquement les 2 étapes pour transformer un CSV postage brut en livrable complet :

```
CSV export → [skill postage-cluster-analyzer] → N rapports MD
          → [scripts/analysis_to_pdf.py]      → N PDF VP-style
          → [second-brain-ingest]             → wiki enrichi
```

## Vault Integration

Lire au démarrage :
- `needhelp-skills/37-postage-cluster-analyzer/SKILL.md` — détails du calcul YoY et de la classification
- `raw/integrated/partners-segmentation-referentiel.md` — classification B2C / B2B2C / B2B / Pureplayer

Écrire :
- `projects/diane-data/analyses/YoY_<CLUSTER>_<PLATFORM_TAG>_Q1_Mars_<YYYY-MM-DD>.md` (rapports MD)
- `projects/diane-data/analyses/pdf/YoY_<CLUSTER>_<PLATFORM_TAG>_VP_<YYYY-MM-DD>.pdf` (PDF VP)
- `raw/daily/<YYYY-MM-DD>.md` — entrée récap dans la daily note
- Proposer l'ingest wiki via `second-brain-ingest` sur les 2-3 MD les plus stratégiques

## Input attendu

CSV avec a minima les colonnes :

```
Posted At, Prestation Name, Partner Name, Platform ID,
Distinct values of Nb Job Published,
Distinct values of Nb Job Paid,
Sum of Ca Net
```

## Paramètres utilisateur à clarifier (AskUserQuestion si absents)

1. **Portée clusters** :
   - Tous (B2C + B2B2C + Pureplayer)
   - 1 seul cluster
   - 2 clusters (ex: B2B2C + Pureplayer pour retail vs affilié)

2. **Portée plateformes** :
   - Consolidé uniquement (1 MD/cluster)
   - FR + INTL + CONSO (3 MD/cluster) ← mode boss VP recommandé
   - FR uniquement (domestic deep-dive)

3. **Livrable** :
   - MD + PDF VP-style (par défaut si "VP", "boss", "direction" mentionné)
   - MD uniquement (analyste)

4. **Ingest wiki** :
   - Oui, pour toutes les sources (par défaut)
   - Non, rester en mode draft

## Workflow pipeline

### Étape 1 — Valider le CSV

```bash
python3 -c "import pandas as pd; df = pd.read_csv('<csv>'); \
  print(df.columns.tolist()); print(df['Platform ID'].value_counts())"
```

Vérifier :
- Colonnes présentes (6 minimum listées ci-dessus)
- `Platform ID` présent et contient au moins FR + 1 pays INTL
- `Posted At` au format `"Month, YYYY"` anglais
- Minimum 13 mois de données (YoY exploitable)

Si une colonne manque : STOP et alerter l'utilisateur.

### Étape 2 — Générer les MD (parallélisable)

Pour chaque combo {cluster × plateforme} demandé, exécuter :

```bash
python scripts/cluster_yoy_analysis.py <csv> \
  --cluster <cluster> \
  --platform <platform> \
  --top 50
```

Matrice typique « mode VP » (9 runs) :

| Cluster | FR | INTL | CONSO |
|---|---|---|---|
| b2c | ✓ | ✓ | ✓ |
| b2b2c | ✓ | ✓ | ✓ |
| pureplayer | ✓ | (~0 data) | ✓ |

Skipper `pureplayer --platform intl` si le volume INTL est < 20 publications (vérification via Platform ID). Le flagger dans le récap.

### Étape 3 — Générer les PDF VP-style

Pour chaque MD produit qui doit devenir un PDF (selon le livrable demandé) :

```bash
python scripts/analysis_to_pdf.py <csv> \
  --cluster <cluster> \
  --platform <platform> \
  --top-main 10 \
  --top-annex 50
```

Le script :
- Recalcule depuis le CSV (ne relit pas le MD — source unique)
- Produit un PDF ≈500-700 KB avec :
  - Cover page + executive summary
  - KPI cards Q1 / Mars (publications, jobs payés, CVR, CA Net)
  - Graphiques : barres comparatives, évolution mensuelle 2025→2026, donut géographique (pour CONSO)
  - Top 10 charts horizontaux (colorés par statut 🚀📈➡️📉🔴)
  - Tableaux Top 10 dans le corps
  - Annexe Top 50 en fin de document

### Étape 4 — Synthèse cross-cluster

Produire un MD unique `projects/diane-data/analyses/YoY_CROSS_CLUSTER_<YYYY-MM-DD>.md` qui met côte à côte les 3 clusters (utiliser la version CONSO) avec :
- Δ% CA Net YoY par cluster
- Poids relatif des clusters dans le total (part du CA)
- Gagnants/perdants top-of-mind (1 phrase par cluster)
- 3-5 recommandations consolidées

### Étape 5 — Mise à jour daily note

Appender dans `raw/daily/<YYYY-MM-DD>.md` :

```markdown
### Pipeline postage YoY exécutée
- CSV source : <path>
- MD produits : N
- PDF produits : M
- Findings top 3 : …
- Livré à : [boss / analyste / wiki]
```

### Étape 6 — Ingest wiki (si demandé)

Déclencher `second-brain-ingest` sur :
- 1 source par cluster (version CONSO en priorité)
- 1 synthèse cross-cluster
- Mise à jour des entités `wiki/entities/market/segment-<cluster>.md`

## Nomenclature de sortie (garantie)

Output MD :
```
projects/diane-data/analyses/YoY_<CLUSTER>_<PLATFORM_TAG>_Q1_Mars_<YYYY-MM-DD>.md
```

Output PDF :
```
projects/diane-data/analyses/pdf/YoY_<CLUSTER>_<PLATFORM_TAG>_VP_<YYYY-MM-DD>.pdf
```

Avec :
- `<CLUSTER>` ∈ `B2C` / `B2B2C` / `PUREPLAYER`
- `<PLATFORM_TAG>` ∈ `FR` / `INTL` / `CONSO` (ou `BE` / `CH` / `GB` / `NL`)

## Récap final à afficher à l'utilisateur

```
✅ Pipeline YoY terminé
📊 Clusters analysés : b2c, b2b2c, pureplayer
🌍 Plateformes : FR + INTL + CONSO (9 combos)
📝 MD produits : 9 (projects/diane-data/analyses/)
📑 PDF VP-style : 9 (projects/diane-data/analyses/pdf/)
🔎 Cross-cluster : YoY_CROSS_CLUSTER_<date>.md
💡 Findings TL;DR :
   - B2B2C FR : -28% CA (alerte)
   - B2C : +X%, porté par …
   - Pureplayer : …
🗂️ Wiki : ingest proposé sur 3 sources + 1 synthèse
```

## Règles de qualité

1. **Jamais de data inventée** — si une cellule est vide ou en NaN, la laisser vide dans le MD/PDF
2. **Δ% non calculable** (division par 0 ou NaN) → label `—` dans la colonne Statut, pas d'invention
3. **Pureplayer INTL** → ne pas générer si < 20 publications totales, mentionner dans le récap
4. **Conversion 7j** → ne s'applique pas ici (données postage, pas ads). Les KPIs CA/publications sont consolidés tous les mois.
5. **Toujours regénérer à partir du CSV** — si l'utilisateur re-uploade un nouvel export, refaire toute la chaîne. Ne jamais retoucher un PDF à la main.

## Erreurs courantes à anticiper

| Erreur | Cause | Fix |
|---|---|---|
| `KeyError: 'Platform ID'` | CSV sans colonne Platform ID | Demander à l'utilisateur un nouvel export avec cette colonne |
| `ModuleNotFoundError: weasyprint` | PDF non installé | `pip install weasyprint --break-system-packages` |
| PDF < 100 KB | Cluster vide pour la plateforme | Vérifier filter_platform() — le cluster n'a peut-être pas d'activité sur cette plateforme |
| MD identique FR et CONSO | Cluster ≈100% FR (ex: Pureplayer) | Normal, skipper INTL pour ce cluster |

## Liens

- [[needhelp-skills/37-postage-cluster-analyzer/SKILL]] — skill enfant analyse MD
- Script PDF : `scripts/analysis_to_pdf.py`
- Script analyse : `scripts/cluster_yoy_analysis.py`
- Wiki ref : [[wiki/synthesis/cross-cluster-yoy-q1-2026]]
