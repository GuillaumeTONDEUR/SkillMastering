---
name: landing-page-optimizer
description: >
  Optimise la performance des landing pages NeedHelp au-delà du copy initial (skill #07).
  Audit CRO (Conversion Rate Optimization), détection de friction UX, analyse heatmap/scroll,
  checks Core Web Vitals, A/B testing LP, alignment intention-Ad-LP. Pilote les LPs sous
  Sanity (#28, #44, #45) et celles des campagnes Ads. Orchestré par SEO-Agent (primaire) et
  Ads-Agent (secondaire pour LP ads). Use when the user asks to execute, audit, generate,
  prioritize, or improve work that clearly matches landing page optimizer, especially NeedHelp
  growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not
  trigger for generic definitions, unrelated one-off questions, simple factual lookups, or
  when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `landing-page-optimizer` workflow or asks for a concrete NeedHelp deliverable in the `landing page optimizer` domain.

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

# 🎯 Landing Page Optimizer — Skill #54

> **Extension du copywriting (#07)** : on ne crée pas la page, on **optimise** celles existantes en continu.

---

## Quand déclencher ce skill

Déclencher quand :
- Une LP existe avec trafic mais **CVR faible** (<1% sur trafic qualifié ou <seuil par catégorie)
- Une LP Ads a un CPA qui grimpe (audit alignement intention)
- Nouveau rapport Search Console avec clics élevés mais conversions faibles
- Core Web Vitals Google dégradent
- Post-campagne : diagnostic "pourquoi la LP a sous-performé"
- Déclaré par Ads-Agent : "LP /content/lp/jardin : 7057 clics, CR 0.21% sur 3 mois — désalignement"

---

## Ce que fait ce skill

### A. Audit CRO initial
1. **Récupère les métriques** : CVR, bounce rate, time on page, scroll depth (via GA4 + GTM server-side)
2. **Compare vs benchmark catégorie** NeedHelp (consulter wiki ou historique similar LP)
3. **Identifie les écarts** (KPIs sous-seuil)
4. **Priorise** : quick wins (copy, CTA) vs deep fixes (UX, technique)

### B. Friction detection
1. **Scroll & attention maps** (si outil disponible : Hotjar, Clarity, Matomo heatmap)
2. **Dropoff funnel** : étapes où users décrochent (form fields, CTA click)
3. **Device breakdown** : mobile vs desktop friction specifique
4. **Intent-LP alignment** : si vient d'ads, le message de la LP match-il le keyword/titre d'ad ?

### C. Core Web Vitals (CWV)
1. **LCP** (Largest Contentful Paint) — cible < 2.5s
2. **INP** (Interaction to Next Paint, remplace FID depuis 2024) — cible < 200ms
3. **CLS** (Cumulative Layout Shift) — cible < 0.1
4. Diagnostic via PageSpeed Insights API (ou Lighthouse CI si CI)
5. Flag pages hors cible → proposition fixes (images, fonts, JS async, etc.)

### D. A/B testing proposal
1. **Hypothesis generator** : pour chaque friction détectée, générer 2-3 hypothèses testables
2. **Spec test** via `#10 experiment-designer` (Data-Agent)
3. **Variant proposal** : copy/layout/CTA/couleur/positionnement
4. **Sample size** & durée estimée (via `#21 ab-test-results-interpreter`)
5. **Routing** : Tier 2 publication du variant via `#45 sanity-page-push` pour LPs Sanity

### E. Message match audit (LP Ads)
1. **Parse** les annonces Ads qui pointent vers la LP
2. **Compare** titres d'annonces (H1/descriptions) vs H1 de la LP + promesse bg
3. **Scoring** : 0-5 alignement
4. **Flag** les LPs désalignées → router vers `#07` pour refresh copy OU vers Ads-Agent pour revoir l'ad

---

## Workflow type — "Audit LP /jardin"

```
Brief: GT dit "la LP /content/lp/jardin sous-performe"
  │
  ▼
Tier 0 — Récup data
  - GA4 export via #33-metabase (Data-Agent en support)
  - Search Console impressions + CTR
  - Ads données si LP Ads (ads-agent en support)
  │
  ▼
Tier 0 — Diagnostic
  - CVR 0.21% vs benchmark catégorie jardin (cible 2-3%) → gap 10×
  - Scroll depth 35% (au CTA principal à 70%)
  - CWV : LCP 4.2s (rouge), INP 280ms (rouge)
  - Mobile 68% du traffic, friction form sur mobile
  - Intent : "jardinier à domicile" vs LP "services jardin pros" → mismatch léger
  │
  ▼
Tier 0 — Rapport MD `raw/outputs/lp-audits/2026-04-17_jardin.md`
  │
  ▼
Tier 1 — Hypothèses A/B + variant draft
  - H1 : "Trouvez votre jardinier de confiance près de chez vous" (vs actuel)
  - CTA plus haut + sticky mobile
  - Optim images → LCP < 2.5s
  - Draft variant Sanity (non publié)
  │
  ▼
Tier 2 — Proposition GT publish variant + lancer test 4 semaines
```

---

## Scope d'écriture

```yaml
write_allowed:
  - projects/pierre-strategy/submissions/**
  - raw/outputs/lp-audits/**   # NOUVEAU dossier — rapports d'audit
  - raw/outputs/sanity-pages/_drafts/**   # variants LP
  - raw/daily/YYYY-MM-DD.md (section LP audits)
```

**Interdits** : publication live Sanity (Tier 2 strict via `#45 sanity-page-push`), modif Ads directe, delete LP existante.

---

## Data-sensible — seuil 18/20

Tous les chiffres CVR, CPA, CWV, CTR **sourcés** :
- Date d'export data
- Fenêtre temporelle (respect règle conversion 7j si CPA Ads)
- Outil source (GA4 export ID, Search Console snapshot date, PageSpeed Insights run ID)

---

## Outputs types

| Output | Tier | Chemin | Format |
|--------|------|--------|--------|
| Rapport audit LP | 0 | `raw/outputs/lp-audits/YYYY-MM-DD_{slug}.md` | MD |
| Hypothèses A/B | 0 | Même rapport | Table |
| Variant copy draft | 1 | `raw/outputs/sanity-pages/_drafts/` | JSON Sanity |
| Test spec | 0 | `raw/outputs/experiments/` | MD |
| Proposition publish variant | 2 | Submission à Pierre | Payload + reco |

---

## 🔗 Collaboration (orchestrée par Pierre)

- **SEO-Agent** (owner primaire) : pour LPs SEO (maillage, registry anti-cannibalisation)
- **Ads-Agent** (owner secondaire) : pour LPs campagnes Ads (alignement intention, CPA)
- **Data-Agent** : fournit les queries GA4/Metabase + interprétation A/B via `#21`
- **Peer review obligatoire** sur Tier 2 variant publish → **Data-Agent** (règle §13 protocole growth)

---

## Dépendances (skills à chaîner)

- `#01 needhelp-brand-context` (tone, positioning)
- `#07 landing-page-copywriter` (pour creation de copy variant)
- `#10 experiment-designer` (spec A/B test)
- `#21 ab-test-results-interpreter` (post-test)
- `#28 / #44 / #45` pour LP Sanity deployment
- `#33 metabase-query-builder` pour GA4 data

---

## ⚠️ Limites

1. **Pas de modif code HTML direct** — toute LP passe par Sanity (pour les LP Sanity) ou par les templates Ads Google/Meta
2. **Pas d'accès heatmap outil tiers direct** — si Hotjar/Clarity, GT export manuellement ou Data-Agent fournit
3. **CWV = snapshot au moment du run** — pas de monitoring continu (cf. brick proposée "Core Web Vitals Monitor" pour ça)
4. **Pas de page speed deep fixes technique** (code splitting, lazy loading) — propose les flags, devs implémentent

---

## Cadence recommandée

| Fréquence | Trigger |
|-----------|---------|
| À la demande | GT ou Agent détecte LP sous-performante |
| Mensuel | Top 5 LPs highest traffic → audit systématique (via scheduled task potentielle) |
| Post-release | Toute nouvelle LP Sanity auditée 14j après publish |

---

*Landing Page Optimizer v1.0 — #54 — 2026-04-17*
