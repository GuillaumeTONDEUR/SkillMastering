---
name: metabase-query-builder
description: >
  Aide à construire des requêtes et dashboards Metabase pour suivre les KPIs NeedHelp.
  Déclencher quand l'utilisateur dit "Metabase", "requête SQL", "dashboard", "query",
  "métriques", "suivi de données", "créer un graphique", "analyser les données", "SQL",
  "BigQuery", "tableau de données", "combien de [X]", "évolution de [Y]". Use when the user
  asks to execute, audit, generate, prioritize, or improve work that clearly matches metabase
  query builder, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity,
  or orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `metabase-query-builder` workflow or asks for a concrete NeedHelp deliverable in the `metabase query builder` domain.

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

# Metabase Query Builder — NeedHelp

## Quand utiliser ce skill

Pour aider le GM à construire des requêtes Metabase (SQL ou interface) afin de suivre l'impact de ses actions sans dépendre d'un data analyst.

## Contexte

- Metabase connecté à la base NeedHelp
- Le GM sait lire du SQL basique mais n'est pas expert
- BigQuery pour les données Search Console
- Objectif : self-service analytics pour prendre des décisions rapides

## Instructions

### Mode 1 — Construire une requête

L'utilisateur décrit ce qu'il veut voir (ex: "je veux voir l'évolution du nombre de missions par catégorie par semaine").

Produire :
```
## 📊 Requête Metabase — [Description]

### En langage naturel
[Reformulation claire de ce que la requête fait]

### SQL
```sql
-- [Commentaire expliquant la logique]
SELECT
  DATE_TRUNC('week', created_at) AS semaine,
  category AS categorie,
  COUNT(*) AS nb_missions,
  COUNT(DISTINCT provider_id) AS nb_prestataires,
  AVG(amount) AS montant_moyen
FROM missions
WHERE status = 'completed'
  AND created_at >= CURRENT_DATE - INTERVAL '12 weeks'
GROUP BY 1, 2
ORDER BY 1 DESC, 3 DESC
```

### Configuration Metabase
- **Type de visualisation** : Ligne (évolution temporelle) ou Barre (comparaison catégories)
- **Axe X** : semaine
- **Axe Y** : nb_missions
- **Série** : categorie
- **Filtres suggérés** : période, catégorie, ville
```

### Mode 2 — Requêtes types NeedHelp

Bibliothèque de requêtes prêtes à l'emploi :

**Funnel de conversion** :
```sql
SELECT
  DATE_TRUNC('week', r.created_at) AS semaine,
  COUNT(DISTINCT r.id) AS demandes,
  COUNT(DISTINCT CASE WHEN q.id IS NOT NULL THEN r.id END) AS avec_devis,
  COUNT(DISTINCT CASE WHEN m.id IS NOT NULL THEN r.id END) AS missions,
  ROUND(100.0 * COUNT(DISTINCT CASE WHEN m.id IS NOT NULL THEN r.id END) / NULLIF(COUNT(DISTINCT r.id), 0), 1) AS fill_rate
FROM requests r
LEFT JOIN quotes q ON q.request_id = r.id
LEFT JOIN missions m ON m.request_id = r.id AND m.status = 'completed'
WHERE r.created_at >= CURRENT_DATE - INTERVAL '12 weeks'
GROUP BY 1 ORDER BY 1
```

**Performance par source d'acquisition** :
```sql
SELECT
  utm_source,
  utm_medium,
  COUNT(*) AS signups,
  COUNT(CASE WHEN first_mission_date IS NOT NULL THEN 1 END) AS activated,
  ROUND(100.0 * COUNT(CASE WHEN first_mission_date IS NOT NULL THEN 1 END) / NULLIF(COUNT(*), 0), 1) AS activation_rate
FROM users
WHERE created_at >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY 1, 2
HAVING COUNT(*) >= 10
ORDER BY activated DESC
```

**Impact campagne partenaire** :
```sql
SELECT
  partner_name,
  DATE_TRUNC('month', created_at) AS mois,
  COUNT(*) AS leads,
  COUNT(CASE WHEN status = 'completed' THEN 1 END) AS missions,
  SUM(CASE WHEN status = 'completed' THEN amount END) AS gmv
FROM requests
WHERE partner_name IS NOT NULL
GROUP BY 1, 2
ORDER BY 1, 2
```

### Règles

1. **Commenter le SQL** — le GM doit pouvoir le relire dans 3 mois et comprendre
2. **Noms de tables et colonnes** — demander au GM les vrais noms (le skill ne connaît pas le schema exact). Proposer des noms probables et demander confirmation
3. **Pas de requêtes destructrices** — jamais de DELETE, UPDATE, DROP. Lecture seule uniquement
4. **Filtres dynamiques** — toujours suggérer les filtres Metabase (période, catégorie, ville) pour rendre le dashboard interactif
5. **Performance** — ajouter WHERE sur les dates pour éviter de scanner toute la table. LIMIT 1000 en dev
6. **Adapter au niveau SQL du GM** — expliquer les JOIN, les CASE WHEN, les window functions si utilisés

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `wiki/entities/tools/metabase.md` — Configuration Metabase, tables disponibles, intégration BigQuery (si exists)
2. `wiki/entities/market/needhelp.md` — KPI marketplace NeedHelp, définitions, contexte métier
3. `wiki/index.md` — Catalogue wiki pour identifier les pages pertinentes

### Écrire après avoir produit un output

- **Output folder** `raw/outputs/` (ou directement dans daily note) — Requête SQL + instructions Metabase dans : `YYYYMMDD_metabase-query_[description].md`
- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger requête créée, KPI targeté, tables utilisées, filtres suggérés, performance notes
