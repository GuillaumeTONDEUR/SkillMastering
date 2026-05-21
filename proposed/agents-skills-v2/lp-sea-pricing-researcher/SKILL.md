---
name: lp-sea-pricing-researcher
description: >
  Sous-skill de #70 lp-sea-bulk-duplicator. Pour un service donné (ex pose cuisine, montage
  meuble PAX), produit un tableau de prix par variante, basé sur le catalogue NeedHelp interne
  (CSV pricing-catalogue) + benchmark concurrence via competitor-intel #04
  (Frizbiz/Yoojo/AlloVoisins/artisans). Output JSON Sanity-ready pour injection dans la
  section `tarif-installation`. Déclencher quand orchestrateur #70 demande un pricing block,
  ou quand GT dit "trouve les prix de pose cuisine", "tableau prix montage meuble". Use when
  the user asks to execute, audit, generate, prioritize, or improve work that clearly matches
  lp sea pricing researcher, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `lp-sea-pricing-researcher` workflow or asks for a concrete NeedHelp deliverable in the `lp sea pricing researcher` domain.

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

# 💰 LP SEA Pricing Researcher — Skill #78

> Sous-skill de #70. Produit un tableau de prix par variante d'un service, basé sur catalogue interne NeedHelp + benchmark marché. Source choisie GT (2026-04-23) : option (b) `competitor-intel` web search (externe, marketing-friendly).

---

## Input attendu

```json
{
  "service_slug": "kitchen-installation",
  "keyword": "pose cuisine ikea",
  "persona": "propriétaire pressé"   // optionnel
}
```

---

## Pipeline (3 STEPS)

### STEP 1 — Lookup catalogue interne
Lire `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\pricing-catalogue-canonical.csv` (507 lignes).
- Filtrer par `Catalogue` ou matching fuzzy sur `Nom complet` contenant le service ou ses synonymes
- Extraire 3-6 variantes pertinentes (ex pour cuisine : "Pose cuisine 2m", "Pose cuisine en L", "Pose îlot central")
- Si moins de 3 matches → STEP 2 (web research)

### STEP 2 — Benchmark marché (via #04 competitor-intel)
Invoque skill #04 `competitor-intel` avec query :
```
Prix moyen 2026 [service NeedHelp] en France — comparer Frizbiz, Yoojo, AlloVoisins, artisans locaux. Donner fourchette basse / médiane / haute par variante typique.
```
Output attendu : 3-6 variantes avec fourchette prix concurrentielle.

### STEP 3 — Synthèse + JSON
Croiser catalogue interne + benchmark marché. Produire :
- **Prix de départ** (min) → utilisé dans hero subtitle "dès XX €"
- **Tableau** : 3-6 lignes [Variante, Prix indicatif, Inclus dans la prestation]
- **Format Sanity** : JSON `columns` block prêt à injecter

---

## Output attendu

```json
{
  "prix_depart": 39,
  "tableau_prix": [
    {
      "variante": "Montage meuble simple (table, chaise)",
      "prix_indicatif": "dès 39 €",
      "duree_estimee": "30 min - 1h"
    },
    {
      "variante": "Meuble IKEA PAX 2 portes",
      "prix_indicatif": "dès 89 €",
      "duree_estimee": "1h30 - 2h"
    },
    {
      "variante": "Dressing complet sur mesure",
      "prix_indicatif": "dès 229 €",
      "duree_estimee": "demi-journée"
    }
  ],
  "sanity_block_json": {
    "_type": "columns",
    "columns": [/* structure ready-to-inject */]
  },
  "sources": [
    "catalogue-internal:But-Caisson",
    "catalogue-internal:But-Bibliothèque-BIB-2_0",
    "competitor-intel:frizbiz-grille-2026"
  ]
}
```

---

## 🗂️ Vault Integration

### À lire
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\pricing-catalogue-canonical.csv`
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\prestation-mapping-canonical.csv` (matching service_slug)

### À écrire
- Rien d'autonome — output retourné à l'orchestrateur #70
- Logger les sources utilisées (pour traçabilité audit GT post-publish)

---

## Garde-fous

1. **Toujours préciser "dès" / "à partir de"** dans les prix (pas de prix fixe sans variabilité)
2. **Cohérence avec NeedHelp brand** : prix doit rester compétitif vs Frizbiz/Yoojo (ne pas survendre)
3. **Si benchmark marché incohérent avec catalogue interne** : flag warning + utiliser fourchette catalogue (interne fait foi)
4. **Maximum 6 variantes** dans le tableau (au-delà = bruit, perte conversion)
5. **TVA** : prix TTC (convention NeedHelp), préciser si artisan auto-entrepreneur (HT possible)
