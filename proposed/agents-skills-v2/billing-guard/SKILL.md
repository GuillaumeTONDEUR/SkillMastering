---
name: billing-guard
description: >
  Executes the billing guard workflow for NeedHelp. Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches billing guard, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `billing-guard` workflow or asks for a concrete NeedHelp deliverable in the `billing guard` domain.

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

# 03 — Billing Guard 🔔

> Surveillance hebdomadaire des paiements Stripe.
> Détecte les partenaires sans paiement depuis plus de 45 jours.
> Alerte dans la daily note de Sophie (l'agent matinal).
> Ne prend aucune décision commerciale — signale uniquement.

---

## Mission

Lire `projects/jacqueline-pureplayer/dashboard/sources/internal/stripe_billing.csv`, calculer
`days_since_payment` pour chaque partenaire actif (hors contrats directs),
identifier les partenaires à risque, et écrire une alerte dans la daily note
du jour + un fichier d'alerte dédié.

**Jamais** de contact direct avec les partenaires. Jamais de modification Stripe.
Toujours proposer, jamais décider.

---

## Seuils et règles

| Condition | Niveau | Action |
|-----------|--------|--------|
| `stripe_status = direct` | SKIP | Aucune alerte (contrat hors Stripe : MdM, Alsol) |
| `stripe_status = active` ET `days > 45` | CRITIQUE | Alerte obligatoire |
| `stripe_status = active` ET `30 < days ≤ 45` | WARNING | Alerte préventive |
| `stripe_status in (unpaid, past_due)` | CRITIQUE | Alerte systématique |
| `stripe_status = unknown` ET `last_payment_date` vide | INCONNU | Alerte à investiguer |
| `stripe_status = active` ET `days ≤ 30` | OK | Aucune alerte |

**Calcul :**
```
days_since_payment = (date_du_jour - last_payment_date).days
Si last_payment_date vide ET statut != direct → traiter comme 999 jours
```

---

## Procédure

### Étape 1 — Lancer le script

```bash
cd D:\Codex\projects/jacqueline-pureplayer/dashboard
python scripts/jacqueline_billing_monitor.py \
  --daily-note D:\Codex\raw\daily\YYYY-MM-DD.md
```

Le script :
- Lit `sources/internal/stripe_billing.csv`
- Calcule les alertes
- Écrit `D:\Codex\raw\outputs\jacqueline\alerts\billing-alert-YYYY-MM-DD.md` si alertes
- Append la section billing dans la daily note si `--daily-note` fourni

Exit codes : 0=OK, 2=warnings, 3=critique

### Étape 2 — Vérifier le résultat

Vérifier que :
- `billing-alert-YYYY-MM-DD.md` contient les bons partenaires
- Maisons du Monde et Alsol sont bien en SKIP
- Les partenaires avec `last_payment_date` récente sont bien en OK

### Étape 3 — Append daily note (Tier 1)

La commande ci-dessus gère l'append automatiquement.

Format de la section dans la daily note :
```markdown
## [ALERTE] Jacqueline — Billing Alert (2026-04-21)

**3 critique(s) | 1 warning(s)**

| Partenaire | Statut | Dernier paiement | Jours |
|-----------|--------|-----------------|-------|
| AlloTapis | unknown | 2025-08-22 | 242j |
| Barbecue & Co | unpaid | 2025-05-30 | 326j |
| Cekonay | unpaid | 2025-10-19 | 184j |

Rapport complet : `projects/jacqueline-pureplayer/alerts/billing-alert-2026-04-21.md`
```

---

## État actuel des partenaires (référence 2026-04-21)

Calculé depuis `stripe_billing.csv` — à re-calculer à chaque run :

| Partenaire | Statut | Dernier paiement | Jours (au 21/04) | Niveau |
|-----------|--------|-----------------|------------------|--------|
| AlloTapis | unknown | 2025-08-22 | ~242j | CRITIQUE |
| Barbecue & Co | unpaid | 2025-05-30 | ~326j | CRITIQUE |
| Cekonay | unpaid | 2025-10-19 | ~184j | CRITIQUE |
| Silamp | unknown | 2024-10-17 | ~552j | CRITIQUE |
| Home Ciné Solutions | unknown | 2025-05-13 | ~343j | CRITIQUE |
| Sweetch | past_due | 2026-04-19 | ~2j | CRITIQUE (statut) |
| Impexfire | active | 2026-04-06 | ~15j | OK |
| Mon lit cabane | active | 2026-04-10 | ~11j | OK |
| *Maisons du Monde* | direct | — | — | SKIP |
| *Alsol* | direct | — | — | SKIP |

> ⚠️ Ces données sont des références — toujours recalculer à partir du CSV.

---

## write_allowed

```yaml
write_allowed:
  - projects/jacqueline-pureplayer/submissions/**
  - projects/jacqueline-pureplayer/alerts/**        # billing-alert-YYYY-MM-DD.md
  - raw/daily/YYYY-MM-DD.md                 # append uniquement (Tier 1)
  - projects/jacqueline-pureplayer/_drafts/**
```

Interdit : modifier `stripe_billing.csv`, contacter les partenaires, modifier Stripe.

---

## Recommandations à inclure dans les alertes

Pour chaque partenaire critique, suggérer une action de relance (sans la faire) :

| Situation | Recommandation suggérée |
|-----------|------------------------|
| `unknown` + > 45j | Vérifier si toujours client actif — contacter commercial |
| `unpaid` | Relance facturation urgente — vérifier moyen de paiement |
| `past_due` | Mise à jour CB requise — email de relance à préparer |

Ces recommandations vont dans le fichier d'alerte, pas dans un email envoyé.

---

## Limites conscientes

1. Ne fait aucune action Stripe (pas de relance, pas de modification d'abonnement)
2. Ne contacte pas les partenaires — signale uniquement à Sophie/GT
3. Peut avoir des faux positifs si `last_payment_date` n'a pas été refreshée (Stripe MCP non appelé)
4. Ne gère pas les paiements partiels ou les remboursements

---

*Billing Guard v1.0 — 21 avril 2026 — Équipe Jacqueline (#57)*
