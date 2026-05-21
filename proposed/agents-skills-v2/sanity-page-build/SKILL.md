---
name: sanity-page-build
description: >
  Génère le JSON Sanity (type "page") à partir d'un article Markdown stocké dans
  projects/theo-seo/articles/. Produit un fichier JSON prêt à être poussé par le skill
  sanity-page-push. Déclencher quand l'utilisateur dit "génère le JSON Sanity", "convertis
  l'article en JSON", "prépare la page pour Sanity", "build la page Sanity", "transforme ce MD
  en JSON Sanity", ou fournit un chemin de fichier .md dans projects/theo-seo/articles/ avec
  l'intention de le publier. Use when the user asks to execute, audit, generate, prioritize,
  or improve work that clearly matches sanity page build, especially NeedHelp growth, SEO,
  Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for
  generic definitions, unrelated one-off questions, simple factual lookups, or when another
  more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `sanity-page-build` workflow or asks for a concrete NeedHelp deliverable in the `sanity page build` domain.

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

# sanity-page-build — Markdown → JSON Sanity

## Rôle
Convertir un article Markdown (issu de `projects/theo-seo/articles/` ou autre) en un document JSON **Sanity** de type `page` respectant exactement le schéma NeedHelp. Le JSON généré est ensuite poussé en Sanity via `sanity-page-push`.

## Config Sanity (figée — ne pas changer)
- **Projet** : `needhelp` (projectId `15w996j8`)
- **Dataset** : `cms` (production)
- **Document type** : `page`
- **pageType** : `"seo"`
- **Locales** : `["fr-fr", "fr-ch", "fr-be"]`

## Input attendu
Un fichier Markdown dans `projects/theo-seo/articles/` (ex: `2026-04-14_info_services-a-domicile-france.md`), avec idéalement :
- Titre H1 en début de fichier
- Frontmatter YAML (title, description, slug, keyword…) si présent
- Sections H2/H3/H4 structurées
- Listes, tableaux, blockquotes, liens

## Output
Un fichier JSON sauvegardé dans :
`raw/outputs/sanity-pages/YYYY-MM-DD_[slug].json`

Puis **l'utilisateur peut appeler `sanity-page-push`** sur ce fichier pour le publier.

---

## 🗂️ Vault Integration

### À lire au démarrage
1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — ton, vocabulaire, positionnement
2. `needhelp-skills/sanity-page-build/references/example-1-fixation-carrelage.json` — patterns page how-to
3. `needhelp-skills/sanity-page-build/references/example-2-prix-meuble-sdb.json` — patterns page prix
4. Le fichier MD source indiqué par l'utilisateur

### Où écrire
- JSON final : `raw/outputs/sanity-pages/YYYY-MM-DD_[slug].json`
- Mettre à jour `wiki/seo-registry.md` : ajouter le mot-clé principal + slug + date

---

## Structure d'un document `page` Sanity

### Champs racine obligatoires
```json
{
  "_type": "page",
  "pageType": "seo",
  "inSitemap": true,
  "locales": ["fr-fr", "fr-ch", "fr-be"],
  "title": "FR [CATÉGORIE] [Sujet court]",
  "headTitle": "[Titre SEO — 50-65 caractères, incluant le mot-clé]",
  "description": "[Meta description 145-160 caractères, incluant le mot-clé + bénéfice + année 2026]",
  "slug": { "_type": "slug", "current": "article/[slug-kebab-case]" },
  "pageCategory": { "_ref": "b9c41699-a08d-4a4f-8c28-0c1c159c552e", "_type": "reference" },
  "content": [ /* array de blocks — voir ci-dessous */ ]
}
```

**Notes** :
- `title` interne = "FR [TYPE] [Sujet]" (ex: "FR PRIX Meuble SDB", "FR FIXATION Patère", "FR INFO Services à domicile")
- `headTitle` = balise `<title>` publique
- `slug.current` = toujours préfixé `article/`

### Types de blocks disponibles dans `content[]`

> ⚠️ **STRUCTURE VALIDÉE via GROQ sur page publiée** (2026-04-15). Ne pas s'en écarter — les erreurs passées venaient d'avoir inventé des wrappers `row` et `column`.

#### 1. Section (le plus courant)
```json
{
  "_type": "section",
  "_key": "abc123",
  "internalTitle": "menu | role | hero | en-bref | astuces | tableau | faq | projet | photos | tendance | diy | cta | resume",
  "rows": [
    {
      "_type": "columns",
      "_key": "...",
      "columns": [
        {
          "_type": "contentBlock",
          "_key": "...",
          "content": [ /* blocks Portable Text + tables + images */ ]
        }
      ]
    }
  ]
}
```

**Points critiques** :
- Les items de `rows[]` ont `_type: "columns"` (et PAS `"row"`). C'est un naming Sanity particulier.
- `columns[]` contient directement des `contentBlock` / `table` / `imageWithAltText`. **Pas de wrapper `column`**.
- Un `contentBlock.content[]` peut contenir à la fois des blocks Portable Text ET des tables (pas de nesting supplémentaire).
- Pour layout 2 colonnes (ex : section "about" sources | à propos) : mettre 2 items dans `columns[]`.

#### 2. heroV2 (première section obligatoire après le menu)
```json
{
  "_type": "heroV2",
  "_key": "...",
  "title": "[H1 public]",
  "content": "Texte simple de l'intro en une seule string (pas de Portable Text).",
  "image": { "_type": "imageWithAltText", "alt": "...", "asset": { "_ref": "image-xxx", "_type": "reference" } },
  "searchBarBlock": { "hasSearchBar": false },
  "trustPilotWidgetBlock": { "hasTrustPilotWidget": false }
}
```

**Point critique** : `heroV2.content` est une **STRING**, pas un array Portable Text. Pour du texte riche dans le hero, utiliser une section contentBlock juste après.

#### 3. commonBlockReference (pour blocs partagés : sommaire, bloc "Sujets liés")
```json
{
  "_type": "commonBlockReference",
  "_key": "...",
  "reference": { "_ref": "[id du common block]", "_type": "reference" }
}
```

#### 4. Tile list "projet" (4 étapes standard NeedHelp)
Bloc réutilisable sur toutes les pages prix/service. Section avec `internalTitle: "projet"`, 4 tiles :
1. Publiez votre demande
2. Recevez des devis
3. Choisissez votre pro
4. Laissez un avis

---

## Portable Text (contenu des blocks)

### Paragraphe normal
```json
{
  "_type": "block",
  "_key": "...",
  "style": "normal",
  "markDefs": [],
  "children": [
    { "_type": "span", "_key": "...", "text": "Texte ", "marks": [] },
    { "_type": "span", "_key": "...", "text": "gras", "marks": ["strong"] },
    { "_type": "span", "_key": "...", "text": ".", "marks": [] }
  ]
}
```

### Titre (h2, h3, h4, h5)
Même structure que paragraphe, avec `"style": "h2"` (ou h3/h4/h5).

### Blockquote (notes, citations, réponses FAQ)
`"style": "blockquote"`

### Liste à puces / numérotée
Ajouter `"listItem": "bullet"` (ou `"number"`) et `"level": 1` au block.

### Lien interne
```json
"markDefs": [
  {
    "_type": "internalLink",
    "_key": "linkKey",
    "reference": { "_ref": "[route id]", "_type": "reference" }
  }
],
"children": [
  { "_type": "span", "text": "ancre", "marks": ["linkKey"] }
]
```

### Lien externe
```json
"markDefs": [
  { "_type": "externalLink", "_key": "...", "href": "https://...", "blank": true }
]
```

### Tableau
```json
{
  "_type": "table",
  "_key": "...",
  "rows": [
    {
      "_type": "tableRow",
      "_key": "row1",
      "cells": ["Prestation", "Fourchette basse", "Fourchette haute"]
    },
    {
      "_type": "tableRow",
      "_key": "row2",
      "cells": ["Plomberie", "800 €", "1 500 €"]
    }
  ]
}
```

**Points critiques** :
- Pas de `columns[]` avec labels séparés — la **première `tableRow` fait office de header**.
- `cells` est un array de **strings simples**, pas d'objets `{_type: "cell", value: "..."}`.
- Le table doit être placé directement dans `contentBlock.content[]`, au même niveau que les blocks Portable Text.

---

## Règles de conversion MD → JSON

### 1. Menu (breadcrumb) — toujours en premier
Générer une section `internalTitle: "menu"` avec :
- Span "Accueil" + link vers route home
- Séparateur " > "
- Span "Catégorie" + link vers la catégorie
- Séparateur " > "
- Span du titre courant (sans lien)

### 2. Hero — deuxième block
- `title` = le H1 du MD
- `content` = **string simple** (premier paragraphe après le H1, collapsé en un seul texte). Si l'intro MD contient du gras/liens, les ignorer ici ou les déplacer dans la section suivante.
- `image` = **toujours avec `asset._ref` résolu** (voir **Fix 1** ci-dessous — ne plus laisser de placeholder sans asset)
- `searchBarBlock.hasSearchBar: false`
- `trustPilotWidgetBlock.hasTrustPilotWidget: false`

#### Fix 1 — Résolution obligatoire de `asset._ref` (2026-04-21, P2.1 gate)

Le JSON produit **DOIT** contenir un `asset._ref` pour chaque `imageWithAltText`. Procédure en cascade :

**Stratégie 1 — Reuse depuis article similaire** (priorité haute)
```groq
*[_type == "page" && pageType == "seo" && defined(content[_type == "heroV2"][0].image.asset._ref) && slug.current match "article/*$keyword*"][0].content[_type == "heroV2"][0].image.asset._ref
```
Où `$keyword` = mot-clé principal de l'article (ex: "plombier", "cuisine", "jardinage"). Prendre le premier match.

**Stratégie 2 — Library lookup par keyword** (fallback)
```groq
*[_type == "sanity.imageAsset" && (title match "$keyword*" || altText match "$keyword*")][0]._id
```
1783 assets disponibles dans la media library (audit 2026-04-21).

**Stratégie 3 — Placeholder universel** (dernier recours)
Si les 2 stratégies renvoient vide → utiliser l'asset placeholder NeedHelp :
- **`_ref`** : `image-34cb8f6a17309bed4e0750e149c50705b7b3d76a-1600x1280-gif`
- **Nom** : `Visuel Home page HERO.gif` (visuel brand cohérent, hero homepage)
- **Dimensions** : 1600×1280 (ratio 1.25)
- **Note** : GIF 2.7 MB — **lourd pour une page SEO**, donc utiliser UNIQUEMENT en dernier recours (stratégies 1 et 2 doivent être tentées d'abord). Si utilisé → loguer un warning dans le récap de build pour que GT sache qu'un remplacement est souhaitable.

**Validation** : le test C2 de `seo-draft-qa` vérifie que chaque image resolve vers un asset Sanity valide.

**Output JSON attendu** :
```json
{
  "_type": "imageWithAltText",
  "alt": "Salle de bain rénovée moderne avec douche italienne",
  "asset": {
    "_type": "reference",
    "_ref": "image-16139e7d969fb94cc3f0a5bee7fc0e5cbbc9be98-500x500-png"
  }
}
```

### 3. Sections principales
Pour chaque H2 du MD → créer une section avec :
- `internalTitle` = version kebab-case du H2 (ou valeur standard si reconnue : "prix", "astuces", "tableau", "faq"...)
- Rows/columns/contentBlock contenant :
  - Un block `style: "h2"` avec le titre
  - Les paragraphes/listes/sous-titres qui suivent

### 4. FAQ
Si une section H2 "FAQ" (ou "Questions fréquentes") est détectée :
- `internalTitle: "faq"`
- Alternance : H3 (question) → blockquote (réponse)

### 5. Tableaux MD
Convertir chaque tableau MD en block `_type: "table"` avec `columns[]` (header) + `rows[]`.

### 6. Bloc "En bref" (optionnel)
Si l'article a un TL;DR / résumé → section `internalTitle: "en-bref"` avec bullets et CTA button_outlined.

### 7. Bloc "Projet" (4 étapes)
Ajouter à la fin d'une section orientée conversion. Réutiliser systématiquement les 4 tiles standard.

### 8. CTA final
Section `internalTitle: "cta"` avec paragraphe + span strong + internalLink vers route devis adaptée (ex: `7d30552e-7ad8-45ca-a0b2-288a5835998a` pour wall mounting).

### 9. Section "About" (Sources + À propos) — toujours en dernier
Section finale avec 2 columns :
- **Sources & Références** : bullets avec externalLink
- **À propos** : auteur (NeedHelp), date publication, date mise à jour

### 10. Liens internes auto-injection (Fix 3 — 2026-04-21, P2.1 gate)

**Objectif** : injecter automatiquement des `internalLink` markDefs dans la prose du JSON, en matchant des mentions d'articles existants sur le site NeedHelp.

**Procédure** (à la fin du build, avant sauvegarde JSON) :

**Étape A — Fetch le corpus Sanity (1 seule GROQ par build)**
```groq
*[_type == "page" && pageType == "seo" && slug.current match "article/*" && defined(slug.current) && !(_id in path("drafts.**"))]{_id, "slug": slug.current, title, headTitle}
```
Résultat : ~230 entrées. Charger en mémoire comme lookup table.

**Étape B — Construire le dictionnaire de matching**
Pour chaque page du corpus :
- Extraire des **patterns de match** :
  - Le slug nettoyé sans `article/` et avec espaces (`article/prix-plombier` → `prix plombier`)
  - Des variantes : singulier/pluriel, avec/sans article défini
  - Les mots-clés principaux extraits du `headTitle` ou du slug
- Associer chaque pattern → le `_id` de la page target

**Étape C — Scan de la prose du JSON en cours de build**
Parcourir tous les `span.text` dans les `contentBlock` **sauf** dans les sections suivantes :
- `menu` (breadcrumb — pas de liens ici)
- `hero` / `heroV2` (pas de liens dans le hero)
- `faq` → skipper les blockquotes (les réponses de FAQ)
- `about` (sources — les externalLink existants suffisent)

Pour chaque span :
- Chercher les patterns du dictionnaire (longest-match-first)
- Si match trouvé ET lien vers cette page pas déjà présent dans l'article → **inject markDef**

**Étape D — Injection markDef `internalLink`**
```json
// Transformer :
{ "_type": "span", "_key": "s001", "text": "notre guide prix plombier", "marks": [] }

// En :
// 1. Split le span en 3 (avant / match / après)
// 2. Générer un _key unique pour le markDef (ex: "il-$(8hex)")
// 3. Ajouter le markDef au parent block.markDefs[]
// 4. Appliquer la mark sur le span du match
{ "_type": "span", "_key": "s001a", "text": "notre guide ", "marks": [] },
{ "_type": "span", "_key": "s001b", "text": "prix plombier", "marks": ["il-a1b2c3d4"] },
{ "_type": "span", "_key": "s001c", "text": "", "marks": [] }
```

Ajouter au block parent :
```json
"markDefs": [
  { "_type": "internalLink", "_key": "il-a1b2c3d4", "reference": { "_ref": "[_id target]", "_type": "reference" } }
]
```

**Étape E — Policies anti-spam**

| Policy | Règle |
|--------|-------|
| Max liens / article target | 1 (pas deux fois le même lien dans un article) |
| Max liens internes total / article | 10 (anti-overlinking) |
| Min gap entre 2 liens | 80 chars de prose |
| Skip pour l'article en cours | Ne jamais lier vers la page en cours de build (auto-link) |
| Priorité sections | `ressources` > `conseils`/`astuces` > corps d'article > `en-bref` |

**Étape F — Validation**
- Le test **H2** de `seo-draft-qa` vérifie que chaque markDef `internalLink._ref` resolve vers un document Sanity valide
- Tous les `_key` des markDefs injectés doivent être uniques

**Étape G — Reporting**
À la fin du build, logger un récap :
```
🔗 Fix 3 — Internal links injection:
  - Corpus fetched: 231 pages
  - Matches found in prose: 15
  - Links injected (after policies): 8
  - Target pages:
    * prix plombier → article/prix-plombier
    * grille tarifaire plomberie → article/grille-tarifaire-plomberie
    ... (8 total)
```

**Note performance** : cette étape ajoute ~2s par build (1 GROQ + scan local). Acceptable.

---

## _key unique
Chaque block/row/column/span/markDef **doit avoir un `_key` unique** dans le document. Générer des clés courtes aléatoires (8 chars hex) ou séquentielles (b1, b2, r1c1…).

---

## 📐 Templates de sections — OBLIGATOIRES

**AVANT toute génération de JSON, lire** : [`references/section-templates.md`](references/section-templates.md)

Ce fichier documente 7 patterns de sections **validés par GT** et extraits de 3 articles exemplaires (`prix-cuisine-ikea`, `guide-porte-garage-portail`, `reparation-store`). Tout nouvel article SEO DOIT suivre l'ordre canonique défini section "#8 Ordre type".

**Patterns obligatoires pour un article prix/guide** :
- **Resume** (2 cols image + chiffres gras — LLMs extraient pour GEO)
- **Tile list photos** (≥4 images 750×750 si article > 1500 mots)
- **Common block reference** (articles liés — pas de section manuelle)
- **Source avec externalLinks OBLIGATOIRES** (≥4 sources, chaque bullet avec markDef externalLink — sans liens, la section n'a **aucune valeur GEO**)

---

## Processus d'exécution

1. **Lire le fichier MD** indiqué par l'utilisateur (ou lister `projects/theo-seo/articles/` si non spécifié et demander lequel)
2. **Extraire le frontmatter** (title, description, slug, keyword)
3. **Parser les sections** (H1 → hero, H2 → sections, H3/H4 → sous-titres, tableaux MD → table blocks, FAQ MD → faq section)
4. **Fix 1 — Résoudre l'image hero** : exécuter la cascade stratégie 1 → 2 → 3 (voir section "Hero" ci-dessus) pour obtenir un `asset._ref` valide avant de construire le heroV2
5. **Générer le JSON** en respectant la structure ci-dessus
6. **Fix 3 — Injecter les liens internes** : appliquer les étapes A-G (voir "Liens internes auto-injection") avant sauvegarde
7. **Valider localement** :
   - Tous les `_key` sont uniques (incluant les markDefs injectés Fix 3)
   - `slug.current` commence par `article/`
   - `title` commence par "FR "
   - `headTitle` ≤ 65 chars, `description` 145-160 chars
   - Premier block = menu, deuxième = heroV2
   - **Hero `asset._ref` présent** (Fix 1)
   - Dernier block = about (sources + à propos)
8. **Sauvegarder** dans `raw/outputs/sanity-pages/YYYY-MM-DD_[slug].json`
9. **Mettre à jour `wiki/seo-registry.md`** avec le mot-clé + slug
10. **Répondre à l'utilisateur** avec :
    - Chemin du JSON généré
    - Récap des blocks créés (count par type)
    - **Fix 1** : source de l'asset hero résolu (stratégie 1, 2 ou 3 + `_ref` utilisé)
    - **Fix 3** : nombre de liens internes injectés + slugs cibles
    - Warnings éventuels (CTA à vérifier, route refs manquantes)
    - Commande suggérée : *"Prêt pour QA — lance `seo-draft-qa` dry-run, puis `sanity-page-push` après validation."*

---

## Route refs connus (à réutiliser)

| Intent | _ref |
|--------|------|
| Wall mounting devis | `7d30552e-7ad8-45ca-a0b2-288a5835998a` |
| Custom furniture devis | `ebd9676f-1aae-4459-94bf-341fd1d09fcf` |
| Custom furniture page | `da00523b-25db-4b64-9551-71345f4b6d3e` |
| Sommaire common block | `fdbb66e5-7c8a-4251-a426-7a46a3c4374a` |
| Page category (SEO articles) | `b9c41699-a08d-4a4f-8c28-0c1c159c552e` |

Si une autre route est nécessaire et inconnue → **demander à l'utilisateur**, ou laisser un placeholder `"_ref": "TODO-[description]"` dans le JSON (signalé en warning à la fin).

---

## Exemple d'appel

**User** : "Build le JSON pour `projects/theo-seo/articles/2026-04-14_info_services-a-domicile-france.md`"

**Codex** :
1. Lit le MD + context + les 2 références
2. Génère le JSON structuré
3. Sauvegarde dans `raw/outputs/sanity-pages/2026-04-14_services-a-domicile-france.json`
4. Retourne un récap : "JSON généré (14 blocks : 1 menu, 1 heroV2, 1 en-bref, 6 sections, 1 projet, 1 faq, 1 cta, 1 about). ⚠️ Image hero à ajouter manuellement. Prêt pour `sanity-page-push`."
