---
name: lp-sea-content-injector
description: >
  Sous-skill de #70 lp-sea-bulk-duplicator. Assemble le JSON Sanity final d'une LP SEA en
  injectant les outputs des sous-skills #71 (pricing) + #07 (copy hero) + #72 (FAQ) + image
  lookup dans la fixture canonique `lp-montage-meuble-reference.json`. Régénère tous les
  `_key` Sanity (12-hex) et un nouveau `_id` UUID v4. Force `inSitemap: false` (no-index).
  Déclencher uniquement par l'orchestrateur #70 au STEP 7. Use when the user asks to execute,
  audit, generate, prioritize, or improve work that clearly matches lp sea content injector,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `lp-sea-content-injector` workflow or asks for a concrete NeedHelp deliverable in the `lp sea content injector` domain.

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

# 🧩 LP SEA Content Injector — Skill #73

> Sous-skill de #70. Prend la fixture canonique + tous les enrichissements et produit un JSON Sanity prêt à `create_documents_from_json`. **Le seul skill qui touche la fixture.**

---

## Input attendu

```json
{
  "fixture_path": "D:\\Codex\\needhelp-skills\\70-lp-sea-bulk-duplicator\\fixtures\\lp-montage-meuble-reference.json",
  "keyword": "pose cuisine ikea",
  "service_slug": "kitchen-installation",
  "slug_target": "pose-cuisine-ikea",   // sera prefixé `lp/`
  "page_category_ref": "<uuid>",         // résolu par orchestrateur STEP 2
  "form_route_ref": "<uuid>",            // ref Sanity formulaire posting
  "image_asset_ref": "image-...-webp",   // ou fallback montage-meuble
  "hero": {                               // output #07 mode SEA
    "title": "Poseur de cuisine",
    "subtitle": "Près de chez vous · dès 150 €",
    "content": "Pose complète de votre cuisine IKEA, Castorama, Leroy Merlin...",
    "searchBar_placeholder": "Pose cuisine, plan travail, crédence..."
  },
  "pricing_block_json": { /* output #71 STEP 3 */ },
  "faq_block_json": { /* output #72 */ },
  "head_title": "Poseur de cuisine près de chez vous · dès 150 € | NeedHelp",
  "description": "Besoin d'un poseur de cuisine rapidement ? Prestataires vérifiés, assurance AXA, devis gratuit. Intervention sous 24-48 h."
}
```

---

## Pipeline

### STEP 1 — Charger fixture
Lire `fixture_path` → JSON parse.

### STEP 2 — Top-level mutations
- `_id` → nouveau UUID v4
- Supprimer `_rev`, `_createdAt`, `_updatedAt`
- `slug.current` → `lp/<slug_target>`
- `title` → "FR <UNIVERS> <Service>" (convention interne)
- `headTitle` → input
- `description` → input
- `pageCategory._ref` → input
- `inSitemap` → `false` (FORCÉ — garde-fou critique no-index)
- `locales` → garder `["fr-fr", "fr-ch", "fr-be"]`

### STEP 3 — Régénération _key (récursif)
Parcourir tout le doc, remplacer chaque `_key` existant par un nouveau hex aléatoire 12 chars. Indispensable Sanity pour éviter collisions.

```python
import secrets
def regenerate_keys(obj):
    if isinstance(obj, dict):
        if '_key' in obj:
            obj['_key'] = secrets.token_hex(6)  # 12 hex chars
        for v in obj.values():
            regenerate_keys(v)
    elif isinstance(obj, list):
        for item in obj:
            regenerate_keys(item)
```

### STEP 4 — Injection block 0 (heroV2)
- `content[0].title` → `hero.title`
- `content[0].subtitle` → `hero.subtitle`
- `content[0].content` → `hero.content`
- `content[0].searchBarBlock.searchBar.placeholderLabel` → `hero.searchBar_placeholder`
- `content[0].image.asset._ref` → `image_asset_ref`
- `content[0].ctas[0].route._ref` → `form_route_ref`

### STEP 5 — Injection block 2 (tarif-installation)
Remplacer `content[2].rows[0]` par `pricing_block_json` (préserver `_key`).

### STEP 6 — Injection block 8 (FAQ)
Remplacer `content[8].rows[0]` par `faq_block_json` (préserver `_key`).

### STEP 7 — Conserver blocks constants
- Block 1 (`gain` commonBlockReference) — INCHANGÉ
- Block 3 — INCHANGÉ
- Block 4 (avis commonBlockReference) — INCHANGÉ
- Block 5 (photos tileList) — INCHANGÉ V1 (V2 : variabiliser images selon service)
- Block 6 (projet) — INCHANGÉ V1
- Block 7 (professionnel) — INCHANGÉ V1
- Block 9 (Trust trustPilotWidget) — INCHANGÉ

### STEP 8 — Préfixe draft
- Préfixer le `_id` final par `drafts.` (Sanity convention)

### STEP 9 — Validation schema
- Vérifier que tous les `_type` requis sont présents
- Vérifier que `inSitemap === false`
- Vérifier que `slug.current.startsWith("lp/")`

---

## Output attendu

```json
{
  "draft_doc": { /* JSON Sanity complet, prêt à create */ },
  "draft_id": "drafts.<uuid>",
  "validation_passed": true,
  "warnings": []  // ex: image fallback utilisée, ref formulaire générique
}
```

---

## 🗂️ Vault Integration

### À lire
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\lp-montage-meuble-reference.json` (fixture canonique)
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\template-mapping.md` (règles)

### À écrire
- Optionnel debug : `raw/outputs/sea-landings/.debug/<keyword-slug>_draft.json` si dry-run

---

## Garde-fous

1. **`inSitemap: false` toujours forcé** — garde-fou critique. Si la valeur change → crash + erreur.
2. **`slug.current` commence par `lp/`** — convention. Crash si absent.
3. **Tous `_key` régénérés** — vérification post-injection (set des _key collectés doit être unique).
4. **Pas de `_rev`** — Sanity rejette si présent au create.
5. **Refs commonBlockReference préservées** — garder les `_ref` originaux des blocks 1 et 4 (sinon perte des contenus partagés).
6. **Validation finale** : count blocks doit == 10 (pas perdre de section).
