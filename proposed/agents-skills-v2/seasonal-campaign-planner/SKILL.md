---
name: seasonal-campaign-planner
description: >
  Planifie les campagnes saisonnières NeedHelp en anticipant les pics de demande. Déclencher
  quand l'utilisateur dit "campagne saisonnière", "plan du mois", "pic d'activité",
  "calendrier campagne", "planning éditorial", "quelles campagnes lancer en [mois]", "préparer
  [saison]", "anticipation saisonnière". Use when the user asks to execute, audit, generate,
  prioritize, or improve work that clearly matches seasonal campaign planner, especially
  NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration
  workflows. Do not trigger for generic definitions, unrelated one-off questions, simple
  factual lookups, or when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `seasonal-campaign-planner` workflow or asks for a concrete NeedHelp deliverable in the `seasonal campaign planner` domain.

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

# Seasonal Campaign Planner — NeedHelp

## Quand utiliser ce skill

Pour anticiper les pics de demande et planifier les campagnes marketing en conséquence.

> **Différence avec `#43 social-seasonality-radar`** : ce skill produit un plan **cross-canal** (Ads + Email + SEO + Provider recruitment + budget alloué) avec timing M-4 → M+1. Pour la version **social-only** qui alimente `#49 social-content-planner` → utiliser `#43 social-seasonality-radar`.

## Dépendances

Charge `needhelp-brand-context` pour les catégories. Chaîne vers `email-lifecycle-builder`, `ad-creative-refresher`, `provider-recruiter`.

## Instructions

### Saisonnalité des services à domicile en France

| Mois | Catégories en pic | Événement/contexte |
|------|-------------------|-------------------|
| Janvier | Plomberie (gel), chauffage, serrurerie | Retour vacances, pannes hiver |
| Février | Plomberie, électricité | Fin d'hiver, préparation printemps |
| Mars | Jardinage, peinture, bricolage | Début printemps, projets rénovation |
| Avril | Jardinage, peinture, nettoyage extérieur | Printemps plein, Pâques |
| Mai | Jardinage, déménagement, climatisation | Ponts de mai, début saison déménagement |
| Juin | Déménagement, jardinage, piscine | Pic déménagement (fin année scolaire) |
| Juillet | Déménagement, jardinage, ménage (locations) | Vacances, locations saisonnières |
| Août | Ménage (retour vacances), déménagement | Retour vacances, préparation rentrée |
| Septembre | Peinture, bricolage, ménage | Rentrée, projets intérieurs |
| Octobre | Chauffage, plomberie, jardinage (automne) | Préparation hiver |
| Novembre | Chauffage, électricité, serrurerie | Début hiver, Black Friday |
| Décembre | Ménage (fêtes), serrurerie, plomberie | Fêtes de fin d'année, urgences |

### Output pour un mois donné

```
## 📅 Plan saisonnier — [Mois Année]

### Catégories prioritaires
1. **[Catégorie #1]** — [Raison du pic] — Volume attendu : [estimation vs mois moyen]
2. **[Catégorie #2]** — [Raison]
3. **[Catégorie #3]** — [Raison]

### Timeline
| Timing | Action | Canal | Skill à utiliser |
|--------|--------|-------|-----------------|
| M-4 semaines | Recruter supply [catégorie] dans zones déficitaires | Outreach | provider-recruiter |
| M-3 semaines | Préparer les landing pages et le contenu SEO | Web | seo-programmatic-generator |
| M-2 semaines | Créer les ads et les séquences email | Ads + Email | ad-creative-refresher + email-lifecycle-builder |
| M-1 semaine | Lancer les campagnes, activer les emails saisonniers | Tous | ads-optimizer |
| Pendant le pic | Monitorer le fill rate, ajuster les budgets | Dashboard | marketplace-health-analyzer |
| M+1 semaine | Post-mortem, collecter les avis, cross-sell | Email | review-intelligence |

### Budget recommandé
| Canal | % du budget mensuel | Justification |
|-------|-------------------|---------------|
| Google Ads | X% | Intent élevé sur [catégorie] |
| Email | X% | Base existante, coût faible |
| SEO/Content | X% | Investissement long terme |
| Social | X% | Awareness + retargeting |

### Messages clés du mois
- **Demand-side** : "[message orienté besoin saisonnier]"
- **Supply-side** : "[message orienté opportunité de revenus]"
- **Cross-sell** : "[pour les clients existants d'une autre catégorie]"
```

### Règles

1. **Anticiper, pas réagir** — les campagnes doivent être prêtes 2-4 semaines AVANT le pic
2. **Supply first** — recruter les prestataires AVANT d'augmenter la demande (sinon le fill rate s'effondre)
3. **Données historiques** — si l'utilisateur fournit les volumes par mois de l'année précédente, les utiliser pour calibrer
4. **Météo-dépendant** — certaines catégories (jardinage, piscine) dépendent de la météo. Prévoir des ajustements

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Catégories NeedHelp disponibles et structuration par service
2. `wiki/synthesis/chantiers-strategiques-2026.md` — Priorités growth NeedHelp et budgets alloués par canal pour l'année
3. `projects/adele-ads/data/daily/` — Données historiques de volume par catégorie et mois (sync Drive `1Zi39v-NVKNCNrheIpDiP9yP2BbnGMJLy`)
4. `wiki/concepts/marketplace/` — Comprendre les patterns saisonniers NeedHelp et les déficits de supply par région

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le mois planifié, catégories prioritaires, budget total recommandé par canal, et timeline de lancement (M-4 à M+1)
- **Optionnel** : créer ou mettre à jour `projects/adele-ads/dashboards/seasonal-planning-YYYY.md` avec le plan complet de l'année
