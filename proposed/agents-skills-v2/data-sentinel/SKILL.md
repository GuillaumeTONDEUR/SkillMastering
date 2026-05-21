---
name: data-sentinel
description: >
  Executes the data sentinel workflow for NeedHelp. Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches data sentinel, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `data-sentinel` workflow or asks for a concrete NeedHelp deliverable in the `data sentinel` domain.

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

# 01 — Data Sentinel 📡

> Gardien de la complétude des données. Avant tout rebuild, data-sentinel vérifie
> que les 4 sources pureplayer sont présentes, fraîches et valides.
> Son verdict `data_complete: true/false` est le **seul signal** qui autorise le rebuild.

---

## Mission

Vérifier chaque mois que les 4 sources de données pureplayer existent dans `D:\Codex\`,
sont récentes (seuils de fraîcheur par source) et contiennent les colonnes attendues.

Si données incomplètes → produire un rapport structuré pour GT et s'arrêter.
Si données complètes → produire le verdict `data_complete: true` pour Jacqueline.

**Jamais** de rebuild, d'écriture CSV billing, ni d'appel externe. Tier 0 uniquement.

---

## Sources à vérifier

| ID | Source | Fichier dans `D:\Codex\` | Fraîcheur max | Colonnes obligatoires |
|----|--------|--------------------------|---------------|-----------------------|
| `metabase` | Export Metabase besoins partenaires | `query_result_*.csv` (glob — plus récent) | 15 jours | Partner Name |
| `ga4_sessions` | Export GA4 sessions catalogue-service | `session_client.catalogue-service*.csv` (glob) | 15 jours | existence + mtime |
| `tableau_partenaires` | Taxonomie partenaires (statique) | `tableau des partenaires par type.csv` (exact) | 365 jours | name, num, description |
| `stripe_billing` | Billing Stripe consolidé | `projects/jacqueline-pureplayer/dashboard/sources/internal/stripe_billing.csv` | 7 jours (mtime fichier) | customer_id, last_payment_date, subscription_status |

---

## Procédure

### Étape 1 — Lancer le script

```bash
cd D:\Codex\projects/jacqueline-pureplayer/dashboard
python scripts/jacqueline_data_check.py --month YYYY-MM
```

Le script retourne :
- Exit 0 → `data_complete: true`
- Exit 1 → `data_complete: false` avec liste des sources manquantes/périmées

### Étape 2 — Lire le JSON de sortie

Chemin : `D:\Codex\raw\outputs\jacqueline\monthly\YYYY-MM\data-check.json`

Clés importantes :
```json
{
  "data_complete": true|false,
  "missing_count": 0,
  "stale_count": 0,
  "sources": [
    {"id": "metabase", "status": "ok", "age_days": 3, ...},
    ...
  ]
}
```

### Étape 3 — Produire status.md

Chemin : `D:\Codex\raw\outputs\jacqueline\monthly\YYYY-MM\status.md`

Le script génère le fichier automatiquement. Vérifier que le contenu est cohérent.

### Étape 4 — Préparer la submission

Inclure dans la submission :
- `pureplayer_specific.data_complete` : true ou false
- Si false : copier le tableau des sources manquantes dans le brief de retour à Jacqueline
- Score rubric (seuil 16/20 car Tier 0 — non data-sensitive au sens MRR)

---

## Format du rapport GT (si données incomplètes)

```markdown
# Rapport Données — YYYY-MM
## Statut : DONNÉES INCOMPLÈTES

| Source | Statut | Action GT |
|--------|--------|-----------|
| Export Metabase | ABSENT | Exporter depuis Metabase → CSV → D:\Codex\ |
| GA4 sessions | OK (3j) | — |
| Tableau partenaires | OK | — |
| Stripe billing | PÉRIMÉ (12j) | Relancer : "Jacqueline, refresh Stripe" |

**Prochaine étape** : une fois les fichiers déposés, relancer Jacqueline.
```

---

## write_allowed

```yaml
write_allowed:
  - projects/jacqueline-pureplayer/submissions/**
  - projects/jacqueline-pureplayer/monthly/*/data-check.json   # via script
  - projects/jacqueline-pureplayer/monthly/*/status.md         # via script
  - projects/jacqueline-pureplayer/_drafts/**
```

Interdit : modifier les CSVs, les pages Evidence, AGENTS.md, INDEX.md.

---

## Limites conscientes

1. Ne fait jamais le refresh Stripe lui-même — il signale la nécessité, Jacqueline déclenche
2. Ne sait pas si les données sont "bonnes" (cohérence métier) — seulement existence + fraîcheur
3. Le seuil GA4 (15j mtime) peut être faussé si le fichier a été copié sans changement de contenu
4. Si plusieurs `query_result_*.csv` existent, prend le plus récent par mtime — peut-être pas le bon mois

---

*Data Sentinel v1.0 — 21 avril 2026 — Équipe Jacqueline (#57)*
