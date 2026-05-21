---
name: lp-sea-template-mapping
source: lp/montage-meuble (Sanity _id c424c123-fdd7-430f-9f57-6efb5494e767)
captured: 2026-04-23
purpose: Cartographie champs constants vs variables vs enrichissables pour duplication bulk
---

# Template canonique LP SEA — `lp/montage-meuble`

> **Confirmé no-index** : `inSitemap: false` au top-level → toutes les LP SEA dupliquées doivent forcer cette valeur. Pas de risque cannibalisation SEO.

## Structure générale

| Type | Valeur |
|---|---|
| `_type` | `page` |
| `pageType` | `landing` |
| `inSitemap` | `false` (NO-INDEX — constant) |
| `locales` | `["fr-fr", "fr-ch", "fr-be"]` (constant) |

## Top-level fields

| Champ | Status | Source/règle |
|---|---|---|
| `_id` | RÉGÉNÉRÉ (UUID v4) | Nouveau UUID à chaque duplication |
| `_rev`, `_createdAt`, `_updatedAt` | OMIS | Sanity les régénère |
| `slug.current` | VARIABLE | `lp/<slug-keyword>` (kebab-case du keyword) |
| `title` | VARIABLE | Convention "FR <UNIVERS> <Service>" (ex: "FR CUISINE Pose") — interne, pas affiché |
| `headTitle` | VARIABLE | `<Titre service> près de chez vous · dès <prix> € \| NeedHelp` |
| `description` | VARIABLE | Meta SEA 150-160 chars — assurance + verif + délai |
| `pageCategory._ref` | VARIABLE | Mapping depuis `page-categories-architecture.csv` selon univers du keyword |

## Content blocks (10 blocks)

| # | _type | internalTitle | Mode | Détail |
|---|---|---|---|---|
| 0 | `heroV2` | (Monteur de meubles) | **VARIABLE** inline | title + subtitle + content + searchBar.placeholderLabel + cta.title |
| 1 | `section` | `gain` | **CONST ref** | `commonBlockReference` `_ref: 7239987e-3a55-4e97-9f30-2c8546deb055` — bloc partagé multi-services |
| 2 | `section` | `tarif-installation` | **VARIABLE** inline | `columns` avec tableau prix par variante du service |
| 3 | `section` | (anonyme) | **VARIABLE** inline | `columns` — séparateur ou contenu secondaire |
| 4 | `section` | (anonyme) | **CONST ref** | `commonBlockReference` `_ref: 1e9ea268-661e-493e-99cf-28e36d...` — bloc avis partagé |
| 5 | `section` | `photos` | **VARIABLE** inline | `tileList` — carrousel images par catégorie |
| 6 | `section` | `projet` | **VARIABLE** inline | `tileList` + cta — projets témoins du service |
| 7 | `section` | `professionnel` | **VARIABLE** inline | `columns` — descriptif type de pro |
| 8 | `section` | `faq` | **VARIABLE** inline | `columns` avec 10 Q/A spécifiques service (généré via lp-sea-faq-builder) |
| 9 | `section` | `Trust` | **CONST inline** | `trustPilotWidget` — locale fr-FR fixe |

## Détail HERO (block 0) — variables critiques

```json
{
  "_type": "heroV2",
  "title": "<Titre service court>",                    // ex: "Monteur de meubles" → "Poseur de cuisine"
  "subtitle": "Près de chez vous · dès <prix> €",       // ex: "dès 39 €" → "dès 150 €"
  "content": "<Description courte 1-2 phrases>",        // bénéfices clés du service
  "orientation": "right",                                // CONST
  "reverseColorMode": true,                              // CONST
  "searchBarBlock": {
    "hasSearchBar": true,                                // CONST
    "searchBar": {
      "_type": "searchBar",
      "desktopCtaLabel": "🔎",                          // CONST
      "placeholderLabel": "<exemples query keyword>"    // ex: "Monter un meuble, IKEA, lit..." → "Poser cuisine, plan travail..."
    }
  },
  "trustPilotWidgetBlock": {
    "hasTrustPilotWidget": true,                         // CONST
    "trustPilotWidget": { "_type": "trustPilotWidget", "locale": "fr-FR" }
  },
  "image": {                                             // VARIABLE
    "_type": "imageWithSizeFit",
    "asset": { "_ref": "<image-ref-Sanity>", "_type": "reference" }
  },
  "ctas": [{
    "_type": "cta",
    "title": "Obtenir mon devis immédiat",               // CONST (ou variante validée)
    "type": "button_outlined_white",                     // CONST
    "route": { "_ref": "fa6f6b16-174b-42f5-944f-3c850cc8e07b", "_type": "reference" }  // VARIABLE — ref formulaire posting du service
  }]
}
```

## Règles _key (Sanity)

- **TOUS les `_key` doivent être régénérés** à la duplication (chaîne hex 12 chars unique)
- Sinon Sanity rejette le doc ou crée des collisions

## Règles `_ref` (références Sanity)

- `pageCategory._ref` → mapper via CSV catégories
- `ctas[].route._ref` → mapper formulaire posting (ex: `/posting/kitchen-installation/start`) — résolu via Prestations-1 sheet
- `commonBlockReference._ref` (blocks 1, 4) → garder tel quel V1 (blocs partagés multi-services). V2 : créer variantes par univers si besoin.
- `image.asset._ref` → mapping via `prestation-mapping-canonical.csv` colonne "Images Sanity" (URL → extraire image-ref). Fallback : ref image montage-meuble actuel `image-773ae564f6d10fc8322e270a0b9fcdd43c0f6f3c-930x704-webp`.

## Sources de vérité (CSVs adjacents)

- `prestation-mapping-canonical.csv` — 1083 prestations × titre + meta + image + balises
- `page-categories-architecture.csv` — univers Sanity (cuisine/sol-mur/menuiserie/...) + URL parent
- `pricing-catalogue-canonical.csv` — 507 lignes prix par variante (Tisalia/But/IKEA/...)
