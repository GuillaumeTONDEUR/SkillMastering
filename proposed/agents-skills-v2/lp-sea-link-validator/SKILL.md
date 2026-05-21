---
name: lp-sea-link-validator
description: >
  Sous-skill de #70 lp-sea-bulk-duplicator. Vérifie tous les liens, refs Sanity et CTAs d'un
  draft LP SEA avant create. Bloque le STEP 9 si un lien est cassé. Couvre : externalLinks
  (markDefs), refs (image/route/category/commonBlock), URLs internes (vérif HTTP 200),
  structure CTA. Déclencher uniquement par l'orchestrateur #70 au STEP 8. Use when the user
  asks to execute, audit, generate, prioritize, or improve work that clearly matches lp sea
  link validator, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social,
  Sanity, or orchestration workflows. Do not trigger for generic definitions, unrelated
  one-off questions, simple factual lookups, or when another more specific NeedHelp skill owns
  the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `lp-sea-link-validator` workflow or asks for a concrete NeedHelp deliverable in the `lp sea link validator` domain.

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

# 🔗 LP SEA Link Validator — Skill #74

> Sous-skill de #70. Vérifie qu'aucun lien/ref cassé n'est créé en draft. **Bloque la pipeline si erreur** — pas de draft pollué.

---

## Input attendu

```json
{
  "draft_doc": { /* output #73 */ },
  "check_external_urls": true,   // option : tester HTTP 200 sur externalLinks (lent mais robuste)
  "strict_mode": true            // si true : bloque pipeline sur warning
}
```

---

## Pipeline (5 STEPS)

### STEP 1 — Inventaire des refs Sanity
Parcourir récursivement le doc, collecter tous les `_ref` :
- `pageCategory._ref` (1)
- `image.asset._ref` (multiple — hero + sections photos/projet)
- `ctas[].route._ref` (formulaires posting)
- `commonBlockReference._ref` (blocks 1, 4)
- Tout autre `_ref` dans markDefs ou liens internes

### STEP 2 — Vérif refs Sanity existent
Pour chaque `_ref` collecté, query Sanity :
```groq
*[_id == $ref][0]{_id, _type}
```
Si retour vide → ref cassée → log error.

### STEP 3 — Vérif externalLinks (markDefs)
Parcourir tous les `markDefs[]._type == "externalLink"` :
- `href` doit être HTTPS
- Si `check_external_urls: true` : HTTP HEAD request → attend 200/301/302 (404 = bloque)

### STEP 4 — Vérif structure CTAs
Pour chaque CTA dans le doc :
- `route._ref` présent
- `title` non vide
- `type` dans la liste valide (`button_outlined_white`, `button_filled`, etc.)

### STEP 5 — Vérif liens internes textuels
Parcourir tous les `block.children[]` pour détecter URLs `https://www.needhelp.com/...` hard-codées (au lieu de markDef link Sanity) → warning (pas erreur — pratique mais sub-optimal).

---

## Output attendu

```json
{
  "passed": true,
  "errors_count": 0,
  "warnings_count": 1,
  "errors": [],
  "warnings": [
    {
      "type": "hardcoded_url",
      "block_index": 6,
      "url": "https://www.needhelp.com/post-job/handiwork/kitchen-installation/start",
      "suggestion": "Convertir en markDef externalLink"
    }
  ],
  "stats": {
    "refs_checked": 12,
    "external_urls_checked": 4,
    "ctas_checked": 3
  }
}
```

Si `errors_count > 0` → `passed: false` → orchestrateur skip STEP 9 (pas de create draft).

---

## 🗂️ Vault Integration

### À lire
- Aucun fichier vault — input vient de l'orchestrateur

### À écrire
- Optionnel : `raw/outputs/sea-landings/.debug/<keyword-slug>_validation.json` si dry-run

---

## Garde-fous

1. **Mode strict par défaut** — toute warning bloque en strict_mode.
2. **Cache résolution refs** — éviter de re-query Sanity 10× pour les mêmes refs (commonBlocks notamment).
3. **Timeout HTTP** : 5s max par URL externe, sinon skip + warning.
4. **Pas d'effet de bord** — purement read-only sur Sanity, ne crée/modifie rien.
5. **Robustesse aux variations de schema** — si nouveau type non-reconnu apparaît : warning, pas crash.
