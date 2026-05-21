---
name: slack-daily-intel
description: >
  Export quotidien automatique des informations importantes depuis Slack (channels publics,
  privés, DMs et group DMs). Scanne les messages des dernières 24h, filtre le bruit, et
  produit un digest structuré dans raw/outputs/slack/ prêt pour l'auto-ingest wiki. Déclencher
  quand l'utilisateur dit "digest Slack", "quoi de neuf sur Slack", "export Slack", "scan
  Slack", "intelligence Slack", "résumé Slack", "qu'est-ce qui s'est dit sur Slack", "messages
  importants Slack", "recap Slack", "Slack du jour", "veille Slack".... Use when the user asks
  to execute, audit, generate, prioritize, or improve work that clearly matches slack daily
  intel, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `slack-daily-intel` workflow or asks for a concrete NeedHelp deliverable in the `slack daily intel` domain.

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

# Slack Daily Intel — NeedHelp

## Pourquoi ce skill existe

Le Growth Manager ne peut pas lire 15 channels Slack chaque matin. Pourtant, des décisions stratégiques, des alertes techniques, des feedbacks clients et des métriques passent chaque jour dans Slack — et sont perdues si personne ne les capte. Ce skill automatise la veille Slack et alimente le second brain (wiki Karpathy) avec les signaux importants.

## Quand l'utiliser

- **Automatiquement** : tâche planifiée lun-ven 8h30 (avant le brief ads de 8h13 qui arrive dans Notion)
- **Manuellement** : "qu'est-ce qui s'est dit sur Slack ?", "digest Slack", "scan les channels"
- **Sur demande spécifique** : "cherche sur Slack ce qui concerne [sujet]"

## Dépendances

- Outils Slack MCP : `slack_search_public_and_private`, `slack_read_channel`, `slack_read_thread`, `slack_search_channels`
- Skill `needhelp-brand-context` (pour le contexte métier et filtrage pertinent)

## Channels à scanner

Les channels sont organisés par priorité. En mode quotidien, scanner tous les niveaux. En mode rapide, se limiter aux P1.

### P1 — Critique (toujours scanner)

| Channel | ID | Ce qu'on cherche |
|---------|-----|------------------|
| #ads_growth | C09FUT34CKE | Rapports ads automatiques, alertes CPA/ROAS, anomalies |
| #braze_alertes | C05GFH3NHK4 | Alertes funnel, chutes d'events, campagnes à 0 envoi |
| #product-releases | C01TE2KAJ9X | Nouvelles features, deploys, fixes — impact sur le growth |
| #alertes-tech | C01FP2A04LE | Incidents serveur, pannes tracking, bugs critiques |
| #url_checker | C08JCF1Q7CG | Rapports SEO hebdo, chutes de trafic, problèmes techniques |

### P2 — Important (scanner quotidiennement)

| Channel | ID | Ce qu'on cherche |
|---------|-----|------------------|
| #general | C0ECFB86B | Annonces entreprise, décisions stratégiques, all-hands |
| #product-bugs | C0466HG77FV | Bugs impactant l'UX/conversion, patterns récurrents |
| #fr-ops | C0320U2LSNM | Problèmes terrain prestataires/clients, plaintes récurrentes |
| #tech-data | C021HM9FB63 | Changements data pipeline, nouveaux events, breaking changes |
| #data | C02892KSK54 | Analyses, dashboards, insights data team |
| #trustpilot | C01D33PL0CX | Avis clients récents, tendances satisfaction |

### P3 — Contexte (scanner si temps/pertinence)

| Channel | ID | Ce qu'on cherche |
|---------|-----|------------------|
| #techdev | — | Discussions archi, choix techniques impactant le produit |
| #documentation | — | Nouvelles docs internes, process updates |
| #suivi_enquêtes_octorenov | C075Y1PJ4RX | Feedbacks Octorenov (B2B2C adjacent) |
| #enquête-métreurs | C07EP258KCN | Qualité supply, feedbacks terrain |
| #inbound_octorenov | C07Q2D1MNC9 | Volume leads Octorenov |
| #octo-bug | C09SWSC4685 | Bugs Octorenov |

### DMs et Group DMs

Scanner les DMs du user connecté (user_id: U0291FC0PK2) avec `slack_search_public_and_private` en filtrant par `channel_types: "mpim,im"`. Focus sur les conversations avec la direction (Guillaume, Matthieu) qui contiennent souvent des décisions stratégiques non documentées ailleurs.

## Instructions

### Étape 1 — Calcul de la fenêtre temporelle

Calculer le timestamp Unix de "hier 8h30" (ou les dernières 24h) pour borner les recherches :

```
Date du jour - 24h = oldest timestamp
```

Si c'est lundi, élargir à 72h (couvrir le weekend).

### Étape 2 — Scan par domaine

Pour chaque domaine, lancer des recherches ciblées avec `slack_search_public_and_private`. Utiliser les paramètres `after` (oldest timestamp) et `sort: "timestamp"` pour n'avoir que les messages récents.

**Domaine ADS & Performance**
```
Recherches :
- "CPA" ou "ROAS" ou "budget" ou "conversion" after:[timestamp]
- in:#ads_growth after:[timestamp] (include_bots: true pour capter les rapports auto)
- "campagne" ou "enchères" ou "quality score" after:[timestamp]
```

**Domaine PRODUCT & TECH**
```
Recherches :
- in:#product-releases after:[timestamp]
- in:#alertes-tech after:[timestamp]
- in:#product-bugs after:[timestamp]
- "deploy" ou "release" ou "fix" ou "bug" after:[timestamp]
```

**Domaine SEO & CONTENT**
```
Recherches :
- in:#url_checker after:[timestamp]
- "SEO" ou "trafic organique" ou "Search Console" ou "ranking" after:[timestamp]
- "Sanity" ou "article" ou "page" after:[timestamp]
```

**Domaine CRM & EMAIL**
```
Recherches :
- in:#braze_alertes after:[timestamp] (include_bots: true)
- "Braze" ou "newsletter" ou "email" ou "campagne email" after:[timestamp]
- "IP warming" ou "deliverability" after:[timestamp]
```

**Domaine OPS & CLIENTS**
```
Recherches :
- in:#fr-ops after:[timestamp]
- in:#trustpilot after:[timestamp]
- "prestataire" ou "client" ou "réclamation" ou "litige" after:[timestamp]
- in:#enquête-métreurs after:[timestamp]
```

**Domaine DATA & ANALYTICS**
```
Recherches :
- in:#data after:[timestamp]
- in:#tech-data after:[timestamp]
- "Metabase" ou "BigQuery" ou "dashboard" ou "métriques" after:[timestamp]
```

**Domaine STRATÉGIE (DMs)**
```
Recherches :
- channel_types: "mpim,im" — messages récents dans les DMs
- Focus : décisions, chiffres, OKRs, budget, partenaires (Casto, BD, IKEA, Mirakl)
```

### Étape 3 — Filtrage intelligent

Le but n'est PAS de tout remonter. Filtrer pour ne garder que ce qui est **actionnable ou informatif pour le Growth Manager**.

**Garder** :
- Chiffres et métriques (CPA, conversions, trafic, NPS, GMV)
- Décisions prises ou à prendre
- Alertes et incidents (surtout tracking, paiement, funnel)
- Nouvelles features ou changements produit
- Feedbacks clients récurrents ou inhabituels
- Changements de process ou d'outil
- Mentions de concurrents ou de partenaires stratégiques
- Tout ce qui concerne les verticales clés (Cuisine, Déménagement, Montage)

**Ignorer** :
- Messages de routine (join/leave, reactions seules, "ok", "merci")
- Rapports bot vides ou répétitifs sans anomalie
- Conversations techniques sans impact business
- Threads résolus sans insight
- Messages de coordination pure ("on se call à 14h ?")

### Étape 4 — Lire les threads importants

Quand un message identifié comme important a un thread (replies), utiliser `slack_read_thread` pour capturer le contexte complet. Les décisions et insights sont souvent dans les réponses, pas dans le message initial.

### Étape 5 — Produire le digest

Générer un fichier Markdown structuré :

```markdown
# Slack Intel — [Date YYYY-MM-DD]

> Scan automatique des dernières 24h (ou 72h le lundi)
> Channels scannés : [liste]
> Messages analysés : ~[X] | Retenus : [Y]

---

## 🔴 Alertes & Incidents
[Si rien : "RAS — aucune alerte détectée"]
- **[Channel]** — [Résumé de l'alerte] — [Impact estimé]
  > Citation clé : "[message exact]" — @auteur

## 📊 Métriques & Performance
- **Ads** : [CPA du jour, anomalies, tendances]
- **SEO** : [mouvements trafic, rapports url_checker]
- **CRM** : [alertes Braze, campagnes, deliverability]
- **Marketplace** : [volumes, fill rate si mentionné]

## 🚀 Product & Tech
- [Deploys, features, fixes du jour]
- [Bugs impactant le business]

## 💬 Voix du client
- [Feedbacks Trustpilot, remontées ops, enquêtes]
- [Patterns ou verbatims notables]

## 🎯 Décisions & Stratégie
- [Décisions prises en DM ou channels stratégiques]
- [Sujets en discussion qui nécessitent un suivi]

## 📋 Actions suggérées
1. [Action concrète basée sur les signaux du jour]
2. [Action]
3. [Action]

---

## Signaux pour le wiki
[Liste des éléments qui méritent d'être ingérés dans le wiki Karpathy]
- [Signal 1 → entité ou concept wiki concerné]
- [Signal 2 → ...]
```

### Étape 6 — Sauvegarde

Sauvegarder le fichier dans :
```
raw/outputs/slack/YYYY-MM-DD_slack-daily-intel.md
```

Ce fichier sera automatiquement ingéré dans le wiki par les tâches auto-ingest (9h, 13h, 18h).

### Mode manuel — Recherche ciblée

Quand l'utilisateur demande "cherche sur Slack ce qui concerne [sujet]", adapter :
1. Utiliser `slack_search_public_and_private` avec le sujet comme query
2. Ne pas se limiter aux 24h — élargir à 7j ou 30j selon le contexte
3. Produire un digest thématique (même format mais focalisé sur le sujet)
4. Nommer le fichier : `raw/outputs/slack/YYYY-MM-DD_slack-intel-[sujet].md`

## 🗂️ Vault Integration

### Lecture au démarrage
| Fichier | Pourquoi |
|---------|----------|
| `raw/integrated/Contexte/NeedHelp-Brand-Context.md` | Contexte métier pour filtrage pertinent |
| `wiki/index.md` | Savoir quelles entités wiki existent déjà |
| `raw/outputs/slack/` (dernier fichier) | Éviter les doublons avec le digest de la veille |

### Écriture
| Fichier | Quoi |
|---------|------|
| `raw/outputs/slack/YYYY-MM-DD_slack-daily-intel.md` | Digest du jour |
| `raw/daily/YYYY-MM-DD.md` | Ajouter section "Slack Intel" dans la daily note |

### Signaux wiki
Chaque digest inclut une section "Signaux pour le wiki" qui liste les éléments à ingérer. L'auto-ingest 3×/jour traitera ces fichiers et enrichira les pages wiki concernées.

## Limites connues

- Les messages bot (rapports automatiques) peuvent être vides dans la recherche si le contenu est dans des attachments/images → utiliser `slack_read_channel` avec `include_bots: true` en fallback
- Les DMs ne sont accessibles que pour le user connecté (U0291FC0PK2)
- Le rate limit Slack peut ralentir le scan si trop de requêtes → prioriser P1, puis P2, puis P3
- Certains channels peuvent ne plus exister ou avoir changé de nom → gérer les erreurs gracefully
