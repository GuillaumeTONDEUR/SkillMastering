---
name: ads-daily-optimizer
description: >
  Optimise les campagnes Google Ads, Facebook Ads et Bing Ads de NeedHelp au quotidien sans y
  passer 3h. Produit un diagnostic rapide + actions immédiates en 10 minutes. Déclencher quand
  l'utilisateur dit "optimise mes ads", "check les campagnes", "comment vont les ads", "CPA
  trop élevé", "budget ads", "performance ads", "Google Ads", "Facebook Ads", "Bing Ads",
  "ROAS", "enchères", "quality score", "mes campagnes", "ads du jour", "audit rapide ads", ou
  uploade un export de campagnes. Use when the user asks to execute, audit, generate,
  prioritize, or improve work that clearly matches ads daily optimizer, especially NeedHelp
  growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not
  trigger for generic definitions, unrelated one-off questions, simple factual lookups, or
  when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `ads-daily-optimizer` workflow or asks for a concrete NeedHelp deliverable in the `ads daily optimizer` domain.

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

# Ads Daily Optimizer — NeedHelp

## ⚡ Mode digest pré-mâché (PRIORITAIRE — économie tokens)

Avant de lire les CSV bruts, vérifier le digest ETL du jour :
`projects/adele-ads/briefs/auto/{today}_adele-etl-digest.md`

- Si `digest_status: ok` → lire **uniquement ce fichier**. Ne pas relire les CSV.
- Si `digest_status: stale` (>24h) ou fichier absent → fallback skill original (parser CSV).

**Couche intelligence à ajouter** (le seul travail Codex dans ce mode) :
- Explication causale des anomalies (pourquoi ce CPA spike ? saisonnalité, concurrence, LP ?)
- Lien avec le wiki (concurrents, historique campagne, pattern récurrent)
- Reco A/B test si anomalie persistante
- Validation ou rejet des candidats T2 avec contexte business

**Ce que Codex NE doit PAS faire** : re-calculer les chiffres déjà dans le digest, re-lire les CSV, re-lister les anomalies déjà détectées.

---

## ⚠️ RÈGLE CRITIQUE — Délai de conversion 7j (à appliquer AVANT toute analyse)

NeedHelp a un **délai de conversion ~7 jours**. Toute reco CPA / conversion / ROAS doit respecter la fenêtre temporelle :

| Fenêtre | Âge des données | Usage autorisé |
|---------|-----------------|----------------|
| **S-0** (semaine en cours) | 0–6j | ❌ Pas d'analyse CPA/conv. Données non consolidées. |
| **S-1** (semaine précédente) | 7–13j | ❌ Pas d'analyse CPA/conv. Les conversions continuent d'arriver. Seules les métriques instantanées (CTR, CPC, impressions, Quality Score, Ad Strength, search terms) sont lisibles. |
| **S-2** | 14–20j | ⚠️ Premier seuil exploitable avec précaution. |
| **S-3 et au-delà** | 21j+ | ✅ Données fiables pour décisions CPA/ROAS. |

**À appliquer systématiquement :**
1. Avant toute reco CPA/conv/ROAS → vérifier la fenêtre temporelle des données.
2. **Jamais** de reco corrective (pause campagne, kill KW, baisse enchères) sur la base d'une métrique S-0 ou S-1 impliquant des conversions.
3. Pour les tendances (CPA qui dérive) : exclure S-0 et S-1 du calcul, recalculer à partir de S-2.
4. Toujours préciser la fenêtre d'analyse dans les recos (ex : "CPA moyen S-3 à S-11 : 34€").
5. Exception : un signal sur **4+ semaines incluant S-2 et antérieures** reste exploitable (ex : campagne 0 conv sur 11 semaines).

---

## Quand utiliser ce skill

Chaque jour ou 2-3× par semaine, pour faire le check rapide des campagnes sans y passer des heures. Ce skill remplace le temps passé à scroller dans l'interface Google Ads en te donnant un diagnostic + actions en 10 minutes.

## Dépendances

Charge `needhelp-brand-context` pour les objectifs CPA/ROAS par catégorie.
Complète les skills existants `ads-optimizer` (création d'annonces), `negative-kw-analyzer` (nettoyage), `ad-creative-refresher` (variantes).

## Contexte NeedHelp

- Google Ads = **80% du budget et des recettes** → toute optimisation ici a un impact massif
- Catégories principales : montage/pose (partenaires Casto, Leroy Merlin, Ikea, Maison du Monde, La Redoute), services à domicile classiques
- Le CAC est trop élevé → chaque € récupéré en wasted spend ou gagné en quality score compte
- Bing Ads = copie des campagnes Google avec ajustements
- Facebook Ads = retargeting + awareness (budget plus faible)

## Instructions

### Mode 1 — Check rapide (5 min)

L'utilisateur colle ou uploade les métriques du jour/de la semaine. Même un copier-coller brut de Google Ads suffit.

Produire un diagnostic express :

```
## ⚡ Check Ads — [Date]

### 🚦 Statut global
[🟢 RAS / 🟡 Points d'attention / 🔴 Action urgente]
[1 phrase : ex: "CPA en hausse sur montage cuisine IDF, le reste est stable"]

### Google Ads
| Métrique | Aujourd'hui/Semaine | vs période préc. | Statut |
|----------|-------------------|-------------------|--------|
| Dépense | €X | +/- X% | |
| Conversions | X | +/- X% | |
| CPA moyen | €X | +/- X% | 🟢🟡🔴 |
| CTR | X% | +/- Xpts | 🟢🟡🔴 |
| Impression share | X% | +/- Xpts | |

**Top campagne** : [nom] — CPA €X, X conversions
**Flop campagne** : [nom] — CPA €X (+X% vs objectif), pourquoi : [diagnostic]

### Actions immédiates (faire maintenant)
1. ⚡ [Action urgente si CPA explose — ex: "Baisser les enchères de 15% sur [campagne]"]
2. 🔧 [Ajustement — ex: "Ajouter [terme] en négatif exact — X clics, 0 conversions, €X gaspillés"]
3. 📊 [Observation — ex: "CTR en hausse sur [campagne], surveiller si ça se confirme demain"]

### Facebook Ads (si données fournies)
[Même format condensé — 3 lignes max]

### Bing Ads (si données fournies)
[Même format condensé — 3 lignes max]
```

### Mode 2 — Audit hebdo approfondi (15 min)

L'utilisateur uploade les exports CSV de la semaine.

```
## 📊 Audit Ads Hebdo — S[X]

### Vue budget
| Plateforme | Dépense | % budget total | Conversions | CPA | ROAS |
|-----------|---------|---------------|-------------|-----|------|
| Google Ads | €X | X% | X | €X | X.X |
| Facebook Ads | €X | X% | X | €X | X.X |
| Bing Ads | €X | X% | X | €X | X.X |
| **Total** | **€X** | **100%** | **X** | **€X** | **X.X** |

### Google Ads — Détail par campagne
| Campagne | Dépense | Conv. | CPA | CPA objectif | Écart | Action |
|----------|---------|-------|-----|-------------|-------|--------|
| [Montage Ikea] | €X | X | €X | €X | +X% | 🟢🟡🔴 [action] |
| [Plomberie IDF] | €X | X | €X | €X | -X% | 🟢 RAS |
| [Brand] | €X | X | €X | €X | | 🟢 |

### Opportunités identifiées
1. **Budget à réallouer** : [campagne A] sous-performe (CPA 2× objectif) → transférer €X/semaine vers [campagne B] qui a du potentiel (impression share 45% = marge de croissance)
2. **Termes de recherche à exclure** : [top 3 termes coûteux sans conversion] → chaîner `google-ads-wasted-spend-auditor` si > 5% du budget
3. **Enchères à ajuster** : [campagne X] a un impression share de X% mais un CPA correct → augmenter les enchères de X%
4. **Créas à rafraîchir** : [campagne X] CTR en baisse depuis 3 semaines → chaîner `ad-creative-refresher`

### Partenaires (campagnes brand/co-branding)
| Partenaire | Campagne | Performance | Notes |
|-----------|----------|-------------|-------|
| Castorama | [nom] | CPA €X | [statut] |
| Ikea | [nom] | CPA €X | [statut] |
| Maison du Monde | [nom] | CPA €X | [statut] |

### Plan d'action semaine prochaine
| Priorité | Action | Impact estimé | Temps |
|----------|--------|---------------|-------|
| 1 | [action] | -X% CPA | 15 min |
| 2 | [action] | +X conversions | 30 min |
| 3 | [action] | +X% impression share | 20 min |
```

### Mode 3 — Réduction du CAC (stratégique)

Quand l'utilisateur dit "mon CAC est trop élevé" ou "comment réduire le CPA" :

```
## 🎯 Plan de réduction CAC — NeedHelp

### Diagnostic CAC actuel
| Canal | CAC actuel | CAC cible | Écart | Levier principal |
|-------|-----------|-----------|-------|-----------------|
| Google Ads Search | €X | €X | +X% | Quality Score + négatifs |
| Google Ads PMax | €X | €X | +X% | Audience signals |
| Facebook Ads | €X | €X | +X% | Retargeting vs cold |
| Bing Ads | €X | €X | | Copier les winners Google |
| SEO (organique) | €X | €0 | | Investissement pages Sanity |

### Leviers par impact (du plus rapide au plus lent)

**Semaine 1-2 (Quick wins)** :
1. Nettoyage négatifs → -X% de wasted spend → économie €X/mois
2. Ajustement enchères par device/heure/géo → -X% CPA
3. Réallocation budget des flops vers les winners → +X% conversions à budget constant

**Mois 1 (Optimisation)** :
4. Amélioration Quality Score (landing page experience + ad relevance) → -X% CPC
5. Refresh des créas fatiguées → +X% CTR → -X% CPA
6. Expansion Bing (copier les campagnes Google qui marchent) → CPA souvent 20-30% moins cher

**Mois 2-3 (Diversification)** :
7. SEO programmatique via Sanity → pages ville × service → trafic gratuit → chaîner `seo-sanity-page-builder`
8. Contenu RS → awareness → retargeting qualifié → CPA retargeting 50% moins cher que cold
9. Email/Braze → réactivation base existante → CAC ≈ €0

**Mois 3-6 (Structurel)** :
10. SEO long-tail → content marketing → trafic organique → réduction structurelle de la dépendance Ads
```

### Règles

1. **Prioriser par impact/temps** — le Growth Manager est seul, chaque minute compte. Les actions de 15 min > les projets de 3 jours
2. **80/20 sur Google Ads** — c'est 80% du revenu. Optimiser ici d'abord, toujours
3. **Ne pas toucher à ce qui marche** — si une campagne performe, la laisser tranquille. Focus sur les flops et les opportunités
4. **CPA objectif par catégorie** — le CPA acceptable pour un déménagement (ticket élevé) n'est pas le même que pour un montage étagère. Toujours contextualiser
5. **Partenaires = brand budget** — les campagnes co-branding Casto/Ikea/etc. ont des objectifs différents (volume, visibilité) que les campagnes performance pure
6. **Bing = copier Google** — pas besoin de réinventer. Importer les campagnes Google qui marchent et ajuster les enchères
7. **Facebook = retargeting d'abord** — en budget limité, le retargeting bat toujours le cold. CPA retargeting typiquement 40-60% moins cher
8. **Données fraîches uniquement** — ne jamais optimiser sur des données de moins de 3 jours (pas assez de signal). Minimum 7 jours pour les décisions budgétaires

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/concepts/ads/google-ads-needhelp-strategy.md` — Stratégie Ads (CPA réel, segmentation intention)
2. `wiki/entities/tools/google-ads.md` — Config Google Ads, campagnes actives, métriques
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Contexte marque
4. `raw/integrated/Contexte/Insights-Strategiques-2026.md` — Chantiers stratégiques 2026

### Lire SI PERTINENT
- `projects/adele-ads/briefs/` — Derniers briefs ads pour tendances récentes
- `wiki/entities/competitors/` — Infos concurrents si analyse Impression Share

### Écrire APRÈS production
1. Rapport quotidien → `projects/adele-ads/briefs/YYYY-MM-DD_optimizer-report.md`
2. Décisions → `projects/adele-ads/decisions/YYYY-MM-DD_decision.md`
3. Recap hebdo → `projects/adele-ads/weekly/recap-semaine-XX.md`
4. Daily note → `raw/daily/YYYY-MM-DD.md`
