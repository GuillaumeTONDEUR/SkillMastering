---
name: dashboard-builder
description: >
  Executes the dashboard builder workflow for NeedHelp. Use when the user asks to execute,
  audit, generate, prioritize, or improve work that clearly matches dashboard builder,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `dashboard-builder` workflow or asks for a concrete NeedHelp deliverable in the `dashboard builder` domain.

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

# 02 — Dashboard Builder 🔨

> Orchestrateur du pipeline rebuild. Ne démarre JAMAIS sans confirmation
> `data_complete: true` de data-sentinel. Chaque `vercel deploy --prod`
> est une action Tier 2 documentée dans la submission.

---

## Mission

Exécuter le pipeline complet de rebuild du dashboard pureplayer :
1. Refresh des dates Stripe (via Stripe MCP + refresh_stripe_dates.py)
2. Reconstruction des données (build_partner_data.py)
3. Build Evidence SPA (npm run sources + npm run build)
4. Deploy dashboard interne (vercel deploy --prod)
5. Build et deploy 8 bundles partenaires isolés (package_partner_share.py × 8)

**Prérequis absolu** : le brief de Jacqueline doit contenir `data_complete: true`.

---

## Prérequis strict

```yaml
# Vérification AVANT toute action
if brief.context.data_complete != true:
  submission:
    verdict: ESCALATE_TO_JACQUELINE
    reason: "data_complete non confirmé — rebuild interdit (règle §3.1 du protocol)"
```

---

## Pipeline étape par étape

### Étape 1 — Refresh Stripe (non-bloquant)

Workflow en 2 phases :

**Phase 1a** — Obtenir les customer_ids :
```bash
python scripts/refresh_stripe_dates.py --customer-ids-only
```

**Phase 1b** — Appeler le Stripe MCP pour chaque customer_id :
- `list_payment_intents(customer=cus_XXX, limit=1)` → obtenir `pi_XXX`
- `fetch_stripe_resources(id=pi_XXX)` → obtenir `created` timestamp
- Convertir timestamp → date ISO, calculer montant en EUR

**Phase 1c** — Écrire le JSON intermédiaire :
Fichier : `projects/jacqueline-pureplayer/dashboard/sources/internal/stripe_payments_live.json`
```json
{
  "cus_XXX": {
    "last_payment_date": "2026-04-10",
    "last_payment_amount_ttc": 238.80,
    "pi_status": "succeeded"
  }
}
```

**Phase 1d** — Patcher les CSVs :
```bash
python scripts/refresh_stripe_dates.py --json-file sources/internal/stripe_payments_live.json
```

> Si Phase 1 échoue : logguer warning et continuer (les données existantes restent valides).

### Étape 2 — Reconstruction données (bloquant)

```bash
cd D:\Codex\projects/jacqueline-pureplayer/dashboard
python scripts/build_partner_data.py
```

Vérifie en sortie : `sources/pureplayer/partner_monthly.csv` mis à jour.
Si exit != 0 → arrêt immédiat + escalation.

### Étape 3 — npm run sources (bloquant)

```bash
npm run sources
```

Vérifie : `[INFO] Done!` dans la sortie. Si erreur → arrêt + escalation.

### Étape 4 — npm run build (bloquant)

```bash
npm run build
```

Vérifie : `Build complete --> ./build`. Si erreur → arrêt + escalation.

### Étape 5 — Deploy interne (Tier 2, bloquant)

```bash
cd build/
vercel deploy --prod
```

URL attendue : `https://build-needhelp.vercel.app`
Vérifier que `"readyState": "READY"` dans la réponse.
Si échec → arrêt + escalation.

### Étape 6 — Bundles partenaires (Tier 2, non-bloquant individuellement)

Pour chaque partenaire dans `partner_tokens.json` :

```bash
cd D:\Codex\projects/jacqueline-pureplayer/dashboard
python scripts/package_partner_share.py --partner "Nom du partenaire"
cd dist-partners/<token>/
vercel deploy --prod
```

Alternativement, utiliser le script orchestrateur :
```bash
python scripts/jacqueline_monthly_rebuild.py \
  --month YYYY-MM \
  --data-check-json projects/jacqueline-pureplayer/monthly/YYYY-MM/data-check.json
```

Partenaires connus (8) : Mon lit cabane, Maisons du Monde, Maisons du Monde - Magasin,
Factory Direct, Matelpro, Alsol, StoreToile, Woodupp.

Si un partenaire échoue → continuer les autres, loguer dans `partners_failed`.

### Étape 7 — Écriture rebuild-log.md

Chemin : `projects/jacqueline-pureplayer/monthly/YYYY-MM/rebuild-log.md`

Généré automatiquement par `jacqueline_monthly_rebuild.py`.
Vérifier manuellement : tous les partenaires listés, URLs correctes, aucun FAILED inattendu.

---

## Gestion des échecs

| Étape | Type | Action |
|-------|------|--------|
| Refresh Stripe | Non-bloquant | Log warning, continuer |
| build_partner_data.py | Bloquant | STOP + ESCALATE_TO_JACQUELINE |
| npm run sources | Bloquant | STOP + ESCALATE_TO_JACQUELINE |
| npm run build | Bloquant | STOP + ESCALATE_TO_JACQUELINE |
| Deploy interne | Bloquant | STOP + ESCALATE_TO_JACQUELINE |
| Package partenaire individuel | Non-bloquant | Log + continuer |
| Deploy partenaire individuel | Non-bloquant | Log + continuer |

Pour les erreurs partenaires, utiliser le mode retry :
```bash
python scripts/jacqueline_monthly_rebuild.py --partner "Nom" --skip-stripe-refresh
```

---

## write_allowed

```yaml
write_allowed:
  - projects/jacqueline-pureplayer/submissions/**
  - projects/jacqueline-pureplayer/monthly/*/rebuild-log.md  # via script
  - projects/jacqueline-pureplayer/_drafts/**
  # Via scripts uniquement (Tier 1) :
  - projects/jacqueline-pureplayer/dashboard/sources/pureplayer/partner_billing.csv
  - projects/jacqueline-pureplayer/dashboard/sources/internal/stripe_billing.csv
  - projects/jacqueline-pureplayer/dashboard/sources/internal/stripe_payments_live.json
# Tier 2 (documenté dans submission) :
tier2_actions:
  - vercel deploy --prod (interne : build/)
  - vercel deploy --prod (partenaires : dist-partners/<token>/)
```

---

## Seuil rubric

**18/20 requis** (data-sensitive : manipule des données de production + deploy public).
Chaque deploy Vercel doit être documenté avec son URL dans la submission.

---

## Limites conscientes

1. Ne modifie jamais les fichiers `pages/*.md` du dashboard
2. Ne modifie jamais `partner_tokens.json` (les tokens sont permanents)
3. Si npm n'est pas dans le PATH → escalation immédiate (ne peut pas fix l'env)
4. Le Stripe MCP est appelé par dashboard-builder lui-même (Codex) — pas via le script Python

---

*Dashboard Builder v1.0 — 21 avril 2026 — Équipe Jacqueline (#57)*
