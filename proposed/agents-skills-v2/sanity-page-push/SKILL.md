---
name: sanity-page-push
description: >
  Pousse un JSON de page (généré par sanity-page-build) vers Sanity dans le projet NeedHelp,
  dataset cms (production), type page. DEMANDE TOUJOURS une validation explicite de
  l'utilisateur avant de créer le document. Déclencher quand l'utilisateur dit "push la page
  Sanity", "publie cette page", "pousse ce JSON sur Sanity", "crée la page sur Sanity",
  "deploy la page", ou fournit un chemin vers un fichier JSON dans raw/outputs/sanity-pages/.
  Use when the user asks to execute, audit, generate, prioritize, or improve work that clearly
  matches sanity page push, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `sanity-page-push` workflow or asks for a concrete NeedHelp deliverable in the `sanity page push` domain.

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

# sanity-page-push — JSON → Sanity

## Rôle
Prendre un fichier JSON (produit par `sanity-page-build`) et le créer comme document `page` dans Sanity. **Toujours demander une validation explicite** avant l'écriture.

## Config Sanity (FIGÉE — NE JAMAIS CHANGER)
- **Projet** : `needhelp`
- **projectId** : `15w996j8`
- **Dataset** : `cms` (production)
- **Document type** : `page`
- **API** : `mcp__fcd382a0-9488-4f97-a5c4-cd47658b45ea__create_documents_from_json`

---

## 🚨 RÈGLE ABSOLUE — Validation obligatoire

**Avant tout appel à `create_documents_from_json`, Codex DOIT :**
1. Lire le JSON
2. Afficher un **preview clair** à l'utilisateur
3. **Attendre une validation explicite** (oui / go / valide / publie)
4. **Ne jamais push si l'utilisateur répond non, attends, modifie, ou toute réponse ambiguë**

**Sans validation explicite → ne pas écrire sur Sanity. Point.**

---

## Input
Soit :
- Un chemin de fichier : `raw/outputs/sanity-pages/YYYY-MM-DD_[slug].json`
- Un JSON collé directement dans la conversation

## Output
- Un document créé dans Sanity (draft ou publié selon choix utilisateur)
- ID Sanity retourné à l'utilisateur
- URL Sanity Studio pour édition
- Note dans `raw/daily/YYYY-MM-DD.md`

---

## 🗂️ Vault Integration

### À lire au démarrage
- Le fichier JSON fourni par l'utilisateur
- `raw/daily/YYYY-MM-DD.md` (pour append le log push)

### Où écrire
- Ajouter une ligne dans `raw/daily/YYYY-MM-DD.md` sous la section "Pages Sanity poussées"
- Mettre à jour `wiki/seo-registry.md` : statut "published" + ID Sanity

---

## Processus d'exécution

### Étape 1 — Lecture & validation locale
1. Lire le fichier JSON
2. **Vérifier la structure** :
   - `_type: "page"` ✓
   - `pageType: "seo"` ✓
   - `slug.current` commence par `article/` ✓
   - `title` commence par "FR " ✓
   - `headTitle` présent et ≤ 65 chars
   - `description` présent, 145-160 chars
   - `pageCategory._ref` présent
   - `content[]` non vide, premier block = menu ou heroV2
   - Tous les `_key` uniques
3. Si une vérif échoue → **stopper** et demander à l'utilisateur de corriger (ou relancer `sanity-page-build`)

### Étape 2 — Preview à l'utilisateur
Afficher un bloc récap :
```
📄 Preview de la page à créer sur Sanity
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Projet      : needhelp (15w996j8)
Dataset     : cms (production)
Type        : page
Title (FR)  : [title]
headTitle   : [headTitle]
Description : [description]
Slug        : /[slug.current]
Catégorie   : [pageCategory._ref]
Blocks      : [N blocks — breakdown par _type]
Locales     : fr-fr, fr-ch, fr-be
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ Warnings :
- [lister les TODO-refs, images manquantes, etc.]

👉 Confirme pour créer la page :
   • "oui" / "go" → créer en draft
   • "publie" / "publish" → créer ET publier immédiatement
   • "non" / "annule" → j'annule le push
```

### Étape 3 — Attendre la réponse
- Utilisateur dit **"oui" / "go" / "valide"** → créer en draft (`create_documents_from_json`, sans publish)
- Utilisateur dit **"publie" / "publish" / "direct"** → créer + `publish_documents`
- Utilisateur dit **"non" / "attends" / "modifie"** → arrêter, demander quoi modifier
- Réponse ambiguë → redemander, ne surtout pas push

### Étape 4 — Push
Appel :
```
mcp__fcd382a0-9488-4f97-a5c4-cd47658b45ea__create_documents_from_json(
  resource: { projectId: "15w996j8", dataset: "cms" },
  documents: [<le JSON>]
)
```
Si l'utilisateur a demandé publish :
```
mcp__fcd382a0-9488-4f97-a5c4-cd47658b45ea__publish_documents(
  resource: { projectId: "15w996j8", dataset: "cms" },
  documentIds: ["<id retourné>"]
)
```

### Étape 5 — Confirmation & logging
Retourner à l'utilisateur :
```
✅ Page créée sur Sanity
━━━━━━━━━━━━━━━━━━━━━━━
_id       : [id]
Status    : draft | published
Studio    : https://needhelp.sanity.studio/structure/page;[id]
Public URL: https://needhelp.com/[slug.current] (si publié)
━━━━━━━━━━━━━━━━━━━━━━━
```

Puis :
- Logger dans `raw/daily/YYYY-MM-DD.md` :
  ```
  ## Pages Sanity poussées
  - [HH:mm] `[title]` → `[_id]` ([draft|published]) — slug: `/[slug.current]`
  ```
- Mettre à jour `wiki/seo-registry.md` :
  ```
  | [mot-clé] | [slug] | [_id] | [published|draft] | [YYYY-MM-DD] |
  ```

---

## Erreurs possibles & gestion

| Erreur | Cause | Fix |
|--------|-------|-----|
| `Schema for schemaId '_.schemas.default' could not be found` | Tentative d'utiliser `create_documents_from_markdown` | Utiliser `create_documents_from_json` (schéma non déployé sur ce projet) |
| Duplicate slug | Slug déjà utilisé sur une autre page | Modifier `slug.current` dans le JSON et relancer |
| Missing _key | `_key` manquant ou dupliqué | Retour à `sanity-page-build` pour régénérer les clés |
| Reference not found (`_ref`) | Un `_ref` pointe vers un doc qui n'existe pas | Corriger l'id ou retirer la référence |

---

## Règles strictes

1. **Jamais** push sans validation explicite de l'utilisateur
2. **Jamais** changer de projet/dataset (toujours `needhelp` / `cms`)
3. **Jamais** utiliser `create_documents_from_markdown` sur ce projet (schéma non déployé)
4. **Toujours** afficher un preview lisible avant de pousser
5. **Toujours** logger dans la daily note + seo-registry après push réussi
6. Si le JSON a des placeholders `"_ref": "TODO-..."` → signaler en warning et **demander confirmation spécifique** avant push

---

## Exemple d'interaction

**User** : "Push la page `raw/outputs/sanity-pages/2026-04-14_services-a-domicile-france.json`"

**Codex** :
1. Lit le JSON, vérifie la structure
2. Affiche preview
3. Attend validation

**User** : "oui publie"

**Codex** :
1. `create_documents_from_json` → récupère _id
2. `publish_documents` sur cet _id
3. Retourne confirmation + studio URL + logge dans daily + seo-registry
