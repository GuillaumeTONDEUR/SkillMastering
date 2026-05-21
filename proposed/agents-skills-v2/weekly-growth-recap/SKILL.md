---
name: weekly-growth-recap
description: >
  Génère le rapport hebdomadaire consolidé du Growth Manager NeedHelp. Orchestre l'analyse des
  données Ads, marketplace et email en un seul rapport structuré. Déclencher quand
  l'utilisateur dit "prépare la weekly", "recap hebdo", "rapport de la semaine", "weekly
  report", "rapport lundi", ou uploade plusieurs fichiers de données en demandant une
  synthèse. Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches weekly growth recap, especially NeedHelp growth, SEO, Ads, CRM, data,
  marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `weekly-growth-recap` workflow or asks for a concrete NeedHelp deliverable in the `weekly growth recap` domain.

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

# Weekly Growth Recap — NeedHelp

## Quand utiliser ce skill

À chaque début de semaine (typiquement lundi matin) pour produire le rapport hebdomadaire consolidé. Ce skill orchestre plusieurs analyses en un seul output cohérent.

> **Différence avec `#30 weekly-growth-dashboard`** : ce skill produit un rapport complet structuré (15-30 min, pour Notion/board/archive). Pour la version 5 minutes feux de signalisation + top 3 actions → utiliser `#30 weekly-growth-dashboard`.

## Dépendances

Ce skill charge automatiquement `needhelp-brand-context` pour le contexte.
Il peut chaîner avec `marketplace-health-analyzer` pour la section santé marketplace.

## Instructions

### Étape 1 — Collecter les inputs

Demander à l'utilisateur les données disponibles parmi :
- **Données Ads** : export CSV Google Ads (campagnes, dépenses, clics, conversions, CPA) ou chiffres collés en texte
- **Données Marketplace** : nombre de demandes, demandes avec devis, missions complétées, nouveaux prestataires, par catégorie si possible
- **Données Email** : envois, open rate, CTR, désabonnements (depuis Braze/Customer.io)
- **Événements notables** : lancement, bug, changement de pricing, saisonnalité

Ne PAS exiger tous les inputs. Travailler avec ce qui est disponible. Si un bloc manque, le noter dans le rapport et passer au suivant.

### Étape 2 — Analyser et produire le rapport

Structure OBLIGATOIRE du rapport :

```
## 📊 Weekly Growth Recap — NeedHelp
### Semaine du [date] au [date]

---

### 🎯 North Star Metric
[Métrique principale : GMV ou missions complétées]
[Valeur] | [Delta vs semaine précédente : +X% ou -X%] | [Delta vs même semaine N-1 si dispo]

---

### 🟢🟡🔴 Statut global
[1 phrase : la semaine en un mot. Ex: "Semaine solide portée par le déménagement, attention au fill rate plomberie Marseille."]

---

### 📈 Highlights (Top 3)
1. [Bonne nouvelle #1 avec chiffre]
2. [Bonne nouvelle #2 avec chiffre]
3. [Bonne nouvelle #3 avec chiffre]

### 📉 Alertes (Bottom 3)
1. 🔴/🟡 [Problème #1 avec chiffre et sévérité]
2. 🔴/🟡 [Problème #2 avec chiffre et sévérité]
3. 🔴/🟡 [Problème #3 avec chiffre et sévérité]

---

### 💰 Performance Ads
| Métrique | Cette semaine | Semaine préc. | Delta |
|----------|--------------|---------------|-------|
| Dépense totale | €X | €X | +X% |
| Conversions | X | X | +X% |
| CPA moyen | €X | €X | +X% |
| CTR moyen | X% | X% | +Xpts |

[2-3 phrases d'analyse : qu'est-ce qui a bougé et pourquoi]
[Top campagne / Flop campagne si pertinent]

---

### 🏪 Santé Marketplace
| Métrique | Valeur | Tendance | Statut |
|----------|--------|----------|--------|
| Fill rate global | X% | ↑↓→ | 🟢🟡🔴 |
| Nouvelles demandes | X | ↑↓→ | |
| Missions complétées | X | ↑↓→ | |
| Nouveaux prestataires | X | ↑↓→ | |
| Time-to-first-quote | Xh | ↑↓→ | 🟢🟡🔴 |

[Analyse supply/demand : zones ou catégories en tension]
[Recommandation si déséquilibre détecté]

---

### 📧 Performance Email
| Métrique | Valeur | Benchmark |
|----------|--------|-----------|
| Emails envoyés | X | |
| Open rate | X% | >40% = 🟢 |
| CTR | X% | >3% = 🟢 |
| Désabonnements | X% | <0.5% = 🟢 |

[Campagne notable si pertinent]

---

### ✅ Actions prioritaires cette semaine
1. **[Action #1]** — [Responsable] — [Impact attendu]
2. **[Action #2]** — [Responsable] — [Impact attendu]
3. **[Action #3]** — [Responsable] — [Impact attendu]

---

### 📝 Notes
[Contexte additionnel, événements à venir, dépendances]
```

### Étape 3 — Adapter le format de sortie

- Si l'utilisateur demande "pour Slack" : version condensée, emojis, pas de tableaux complexes (Slack les rend mal), utiliser des blocs `>` pour les highlights
- Si l'utilisateur demande "pour Notion" : version complète avec tableaux, toggles suggérés, callouts
- Par défaut : markdown complet (copiable partout)

## Règles

- Toujours commencer par la North Star metric — c'est la première chose qu'on lit
- Les deltas doivent être en % quand c'est un ratio, en valeur absolue quand c'est un volume
- Les alertes doivent être actionnables, pas juste descriptives ("CPA +15%" → "CPA plomberie IDF en hausse de 15%, vérifier les enchères et le quality score")
- Ne jamais inventer de chiffres. Si une donnée manque, écrire "[Données non disponibles]"
- Limiter le rapport à 1 page écran (environ 40 lignes). L'objectif est la lisibilité, pas l'exhaustivité
- Les actions doivent être SMART : spécifiques, avec un owner et un impact attendu

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/index.md` — Vue d'ensemble du wiki pour contexte
2. `wiki/log.md` — Dernières ingestions et activité wiki de la semaine
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Contexte marque
4. `raw/integrated/Contexte/Insights-Strategiques-2026.md` — Chantiers stratégiques
5. `raw/integrated/Notion-Navigation.md` — Liens Notion

### Lire SI PERTINENT
- `raw/daily/` — Notes quotidiennes de la semaine écoulée
- `projects/adele-ads/briefs/` — Briefs ads de la semaine
- `wiki/concepts/ads/` et `wiki/concepts/seo/` — Pour ancrer l'analyse

### Écrire APRÈS production
1. Recap → `raw/daily/YYYY-MM-DD_weekly-recap.md`
2. Page Notion → via MCP Notion
