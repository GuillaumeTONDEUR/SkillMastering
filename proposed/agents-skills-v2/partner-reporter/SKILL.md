---
name: partner-reporter
description: >
  Executes the partner reporter workflow for NeedHelp. Use when the user asks to execute,
  audit, generate, prioritize, or improve work that clearly matches partner reporter,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `partner-reporter` workflow or asks for a concrete NeedHelp deliverable in the `partner reporter` domain.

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

# 04 — Partner Reporter 📬

> Créateur des communications partenaires mensuelles.
> Deux outputs selon les résultats : draft Gmail (bons résultats)
> ou tableau de recommandations Matthieu (résultats mixtes/mauvais).
> JAMAIS d'envoi automatique. JAMAIS d'email pour les partenaires en difficulté.

---

## Mission

Analyser les résultats mensuels de chaque partenaire avec un dashboard (8 partenaires
dans `partner_tokens.json`). Créer les communications appropriées selon les résultats.

**Règle d'or** : create_draft uniquement — `mcp__7584d93d-*__create_draft`, jamais `send`.
Le draft reste dans la boîte Gmail de GT jusqu'à sa validation manuelle.

---

## Sources de données

```
Sources lues (Tier 0) :
  projects/jacqueline-pureplayer/dashboard/sources/pureplayer/partner_monthly.csv
    → sessions, published, paid, ca_net par mois par partenaire
  projects/jacqueline-pureplayer/dashboard/sources/pureplayer/partner_billing.csv
    → billing_email, stripe_status, last_payment_date
  projects/jacqueline-pureplayer/dashboard/partner_tokens.json
    → liste des 8 partenaires avec dashboard
```

---

## Segmentation des partenaires

```
Pour chaque partenaire dans partner_tokens.json :

  Condition A : stripe_status = 'active' ?
  ├── NON → reco Matthieu (facturation problématique)
  │
  └── OUI :
      Condition B : last_payment_date ≥ 1er jour du mois M-1 ?
      ├── NON → reco Matthieu (retard facturation)
      │
      └── OUI :
          Condition C : tendance positive (paid↑ OU sessions↑ vs M-1) ?
          ├── OUI → Gmail draft (bons résultats)
          └── NON → reco Matthieu (résultats mitigés)
```

**Partenaires direct (Maisons du Monde, Alsol)** :
- `stripe_status = direct` → Condition A = false → reco Matthieu
- Exception : si paid > 0 sur le mois → on peut quand même les inclure dans reco positive

---

## Format du draft Gmail (bons résultats)

**Créer via :** `mcp__7584d93d-ea3d-4ab9-98d0-ae0a5ddf7ea4__create_draft`

```
Objet : Votre rapport NeedHelp — [mois YYYY]
À     : [billing_email de partner_billing.csv]
De    : (compte Gmail connecté au MCP — adresse GT)
```

Corps :
```
Bonjour,

Voici votre rapport mensuel NeedHelp pour [mois YYYY].

[TABLEAU RÉSUMÉ — 3 derniers mois]
| Mois     | Sessions | Besoins publiés | Besoins payés | CVR |
|----------|----------|-----------------|---------------|-----|
| Fév 2026 | XXX      | XX              | XX            | X%  |
| Mar 2026 | XXX      | XX              | XX            | X%  |
| Avr 2026 | XXX      | XX              | XX            | X%  |

[TENDANCE vs mois précédent]
▲ Sessions : +XX% | ▲ Besoins payés : +XX%

[LIEN DASHBOARD]
Consultez votre tableau de bord complet : [URL depuis partner_tokens.json → token]

Pour toute question, n'hésitez pas à répondre à cet email.

Cordialement,
L'équipe NeedHelp
```

Sauvegarder aussi le texte dans :
`projects/jacqueline-pureplayer/monthly/YYYY-MM/partner-reports/drafts/[slug]-email-draft.md`

---

## Format du tableau de recommandations Matthieu

Fichier : `projects/jacqueline-pureplayer/monthly/YYYY-MM/partner-reports/matthieu-reco.md`

```markdown
# Table Recommandations Partenaires — YYYY-MM
> Pour Matthieu — partenaires nécessitant une action commerciale

Généré le : YYYY-MM-DD | Partenaires analysés : 8 | Concernés : X

| Partenaire | Statut Stripe | Dernier paiement | Sessions M | Paid M | vs M-1 | Situation | Recommandation | Priorité |
|-----------|---------------|-----------------|------------|--------|--------|-----------|----------------|----------|
| Alsol | direct | — | — | 0 | -100% | Aucun job payé en mars | Appel de suivi — vérifier intégration NeedHelp | HAUTE |
| Woodupp | active | 2026-04-01 | — | 0 | 0 | 0 payé sur 2026 | Analyser les besoins publiés — propose d'activer une promo | HAUTE |
| Barbecue & Co | unpaid | 2025-05-30 | — | — | — | 326j sans paiement | Relance commerciale urgente — à appeler cette semaine | CRITIQUE |

## Audit site partenaire — Phase 2 (TODO)
[ ] Vérifier visibilité NeedHelp sur site partenaire
[ ] Vérifier lien tracké (UTM ou ID partenaire)
[ ] Vérifier bouton d'appel à l'action fonctionnel
```

---

## Calcul de la tendance (Condition C)

Depuis `partner_monthly.csv` :

```python
# Mois M = mois courant (ou dernier mois avec données > 0)
# Mois M-1 = mois précédent

paid_M   = partner_monthly[partner][month_M]["paid"]
paid_M1  = partner_monthly[partner][month_M1]["paid"]
sessions_M  = partner_monthly[partner][month_M]["sessions"]
sessions_M1 = partner_monthly[partner][month_M1]["sessions"]

# Tendance positive si AU MOINS UN de ces critères :
# 1. paid_M > paid_M1 (plus de jobs payés)
# 2. sessions_M > sessions_M1 * 0.95 (sessions stables ou en hausse)
# 3. paid_M >= 5 (seuil absolu — même si M-1 était 0, c'est un bon résultat)
```

---

## Audit site partenaire (Phase 2 — placeholder v1.0)

En v1.0, créer une checklist manuelle dans `matthieu-reco.md` pour chaque partenaire.
En v2.0 (Chrome MCP), naviguer sur le site partenaire et vérifier :
1. Widget / bouton NeedHelp visible sur la page d'accueil ou page services
2. Lien vers NeedHelp avec UTM ou `?partner_id=XXX`
3. Flux de redirection fonctionnel vers catalogue.needhelp.com/[partenaire]

---

## write_allowed

```yaml
write_allowed:
  - projects/jacqueline-pureplayer/submissions/**
  - projects/jacqueline-pureplayer/monthly/*/partner-reports/**
  - projects/jacqueline-pureplayer/_drafts/**
# Tier 1 (exécuté + documenté dans submission) :
tier1_actions:
  - create_draft via Gmail MCP (mcp__7584d93d-*__create_draft)
    → documenter dans submission : draft_id, to, subject, timestamp
    → rollback possible : supprimer le draft via Gmail MCP
```

---

## Limites conscientes

1. JAMAIS `send` — uniquement `create_draft`
2. JAMAIS de draft pour les partenaires avec `stripe_status != active` ou retard facturation
3. Ne crée pas de draft pour Maisons du Monde (contrat direct — email géré manuellement)
4. La tendance ne prend pas en compte la saisonnalité (un mois creux = reco à tort)
5. Phase 2 (audit site) = non implémenté en v1.0

---

*Partner Reporter v1.0 — 21 avril 2026 — Équipe Jacqueline (#57)*
