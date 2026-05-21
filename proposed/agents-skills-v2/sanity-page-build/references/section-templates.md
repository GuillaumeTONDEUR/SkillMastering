# Section Templates — Patterns réutilisables sanity-page-build

> Extraits 2026-04-21 depuis 3 articles NeedHelp exemplaires :
> - `article/prix-cuisine-ikea` (35a44d63)
> - `article/guide-porte-garage-portail` (bc9ba4b6)
> - `article/reparation-store` (cd2c2111)
>
> **Enrichi 2026-04-22 v8** (validé GREEN par GT) avec 11 règles ci-dessous.
>
> Ces patterns sont **validés par GT** et doivent être réutilisés dans tout nouvel article SEO.

---

## 🔴 RÈGLES v8 ABSOLUES (feedback GT 2026-04-22)

### R1. Title doc
- Format : `FR [TOPIC] [SUBJECT] [YEAR]` — JAMAIS de marqueur version ou draft dans le title. Le title est visible sur le site en prod.
- ❌ `"FR PRIX Rénovation Salle de Bain 2026 (v8 tiles fix)"` → ✅ `"FR PRIX Rénovation Salle de Bain 2026"`

### R2. Breadcrumb 3 niveaux SANS "Accueil"
- Format : `Article > [Topical Cluster] > [Titre article sans lien]`
- "Accueil" est implicite, NE PAS l'ajouter
- 2 internalLinks : Article (meta route) + Topical Cluster (`bathroom`, `kitchen`, etc.)

### R3. `section.title` NATIF, pas h2 dans contentBlock
- Utiliser le champ `title` du section object Sanity
- **RETIRER** le block `style: "h2"` du contentBlock correspondant
- Sanity affiche automatiquement le title comme H2 de la section
- Exception : section `menu`, `photos` n'ont pas besoin de title

### R4. Sauts de ligne entre tableaux consécutifs
- Quand 2 tableaux suivis d'un texte intermédiaire → ajouter blocks `normal` vides avant ET après le texte
- Évite que les blocs se collent visuellement
- Pattern : `columns(table1)` → `columns(contentBlock[empty, text, empty])` → `columns(table2)`

### R5. Listes > 4 sous-paragraphes = 2 colonnes
- Si une section a 6+ H3/subsections (ex: `postes-budget` avec 6 postes) → split en 2 colonnes `size: 2`
- Première moitié dans contentBlock gauche, deuxième moitié dans contentBlock droite
- Exemple : section "montage" de page `84502cd3-8185-4571-a0ed-624508a1964c`

### R6. CTA `button_outlined` après Résumé express
- Obligatoire : `cta` avec `type: "button_outlined"` + route devis du Topical Cluster
- Titre exemple : `"Demander un devis pour la rénovation"` (à adapter au thème)
- Placement : dans la section `resume`, après la row `columns` du 2-col image+chiffres

### R7. Section "Passez à l'action" (cta final) SUPPRIMÉE
- Redondante avec section `strategies` qui précède
- NE PAS générer cette section

### R8. Section "en-bref" table SUPPRIMÉE si résumé express présent
- Doublon avec `resume` 2-col — choisir l'un ou l'autre, pas les deux
- Privilégier `resume` (plus GEO-friendly)

### R9. Auteur raccourci
- Format : `"Auteur : Guillaume T - NeedHelp."`
- ❌ `"Auteur : Guillaume T., Expert Travaux & Installation, NeedHelp."`

### R10. Sources = URLs PROFONDES
- Jamais homepages génériques (`capeb.fr`, `ffbatiment.fr`)
- Toujours pages spécifiques (`capeb.fr/toute-l-actualite/...`, `ffbatiment.fr/conjoncture/...`)
- 7 sources standard : CAPEB, FFB, Service-Public, Légifrance, ANAH, DGCCRF, AFNOR

### R11. Photos filter STRICT par thème
- Aucune image hors-sujet (ex: terrasse dans article SDB)
- Match par keyword slug de l'article (`salle-de-bain` → seules images matching ce keyword)
- Fallback : hero asset dupliqué plutôt qu'image random

---

## 📍 Route refs — Topical Clusters (à utiliser dans breadcrumb)

| TC slug | _ref | Label FR |
|---------|------|----------|
| `bathroom` | `3f337f98-4aa7-4c83-aa7c-9c6db5abc362` | Salle de Bains |
| `kitchen` | `4ad2d86d-4535-417f-be59-bdf2c74c6107` | Cuisine |
| `plumbing-heating` | `e23d47d3-4e25-47c3-890c-ef308cc96f40` | Plomberie & Chauffage |
| `carpentry` | `e61428ea-593f-47a6-bff9-2c67295602d0` | Menuiseries |
| `moving` | `114b352e-ea5e-45bc-a04c-5b08b19e86e3` | Déménagement |
| `electricity` | `5f14afec-8c3b-45b3-ae7a-1c8fa4e509cc` | Électricité |
| `outdoor` | `f0925df6-6f68-4e30-8fb4-ae7fb19decbb` | Extérieur |
| `floor-wall` | `cedd3163-e9d4-46f8-8398-7ac9f83a5762` | Sol & Mur |
| `gardening` | `0c261229-9111-4be3-87c6-7623088f61be` | Jardinage |
| `furniture-decoration` | `46a813b4-36cd-42c4-a3d0-a8b42752af17` | Mobilier & Décoration |

**Meta route Article** : `2dd6e29c-94c4-4ded-9078-3323e45e99bc` (utilisé comme 1er link du breadcrumb)

## 📍 Route refs — CTA Devis par TC

| TC | Route ref devis | Title CTA |
|----|-----------------|-----------|
| `bathroom` | `c7d190fd-7ca7-4992-b4c1-509189ffbfaf` | "Demander un devis pour la rénovation" |
| autres | À identifier via GROQ future | À définir |

**TODO Michel** : lister les autres route refs devis via GROQ pour compléter la table.

---

---

## 1. Resume section (2 colonnes : image + chiffres clés)

**Placement** : juste après le hero, avant le sommaire.
**internalTitle** : `resume`
**Pourquoi** : accroche visuelle + bullets gras pour scan rapide → bon pour GEO (IA extraient les chiffres).

```json
{
  "_type": "section",
  "_key": "sec-resume",
  "internalTitle": "resume",
  "rows": [
    {
      "_type": "columns",
      "_key": "co-resume",
      "size": 2,
      "columns": [
        {
          "_type": "imageWithAltText",
          "_key": "img-resume",
          "alt": "[alt thématique]",
          "asset": {"_type": "reference", "_ref": "[image-xxx]"}
        },
        {
          "_type": "contentBlock",
          "_key": "cb-resume",
          "content": [
            {"_type": "block", "style": "h3", "children": [{"_type": "span", "text": "📌 Résumé express : [sujet]"}]},
            {"_type": "block", "style": "normal", "listItem": "bullet", "level": 1,
             "children": [
               {"_type": "span", "text": "Texte intro ", "marks": []},
               {"_type": "span", "text": "chiffre en gras", "marks": ["strong"]},
               {"_type": "span", "text": " suite texte.", "marks": []}
             ]}
            // ... 4-6 bullets avec pattern span normal + span strong (chiffre) + span normal
          ]
        }
      ]
    }
  ]
}
```

**Règle GEO** : chaque bullet doit contenir au moins **1 span strong avec un chiffre clé** pour que les LLMs extraient facilement.

---

## 2. Sommaire section (2 colonnes : texte + image, inversé)

**Placement** : après resume. Même structure que resume mais image à droite.
**internalTitle** : `sommaire`

Identique au pattern 1 avec `columns` inversé : `contentBlock` en premier, `imageWithAltText` en second.

---

## 3. Section 2 colonnes texte (sections précision, comparaison)

**Placement** : dans le corps de l'article pour des comparaisons, précisions, avant/après.
**internalTitle** : `precision`, `comment`, `comparison`, `reduction`, `professionnel` (peut avoir 3 colonnes)

```json
{
  "_type": "section",
  "internalTitle": "precision",
  "rows": [
    {
      "_type": "columns",
      "size": 2,
      "columns": [
        {"_type": "contentBlock", "content": [/* blocks texte */]},
        {"_type": "contentBlock", "content": [/* blocks texte */]}
      ]
    }
  ]
}
```

**Variante 3 colonnes** : `size: 3` avec 3 `contentBlock` (ex: section `professionnel` de prix-cuisine-ikea).

---

## 4. Section tile list (galerie photos)

**Placement** : après le corps principal, avant la FAQ.
**internalTitle** : `photos`, `galerie`

```json
{
  "_type": "section",
  "internalTitle": "photos",
  "rows": [
    {
      "_type": "tileList",
      "_key": "tl-photos",
      "tiles": [
        {
          "_type": "tile",
          "_key": "tile1",
          "size": 1,
          "image": {
            "_type": "image",
            "asset": {"_type": "reference", "_ref": "image-xxx-750x750-png"}
          }
        }
        // ... 4 tiles minimum recommandé (format carré 750×750 idéal)
      ]
    }
  ]
}
```

**Règle** : toujours **4 tiles minimum** pour que la galerie ait de l'impact visuel. Images **au format carré 750×750** (retrouvées via Fix 1 stratégie 2 library lookup).

---

## 5. Section "projet" (4 étapes + CTA)

**Placement** : avant-dernière section (avant FAQ et about).
**internalTitle** : `projet`

Contient 2 rows : tileList des 4 étapes + CTA button.

```json
{
  "_type": "section",
  "internalTitle": "projet",
  "rows": [
    {"_type": "tileList", "tiles": [/* 4 tiles = 4 étapes */]},
    {
      "_type": "cta",
      "route": {"_type": "reference", "_ref": "[route-devis-id]"},
      "title": "Démarrer un projet",
      "type": "button_variant"
    }
  ]
}
```

**CTA types** disponibles : `button_variant` (bouton plein), `arrow` (flèche).

---

## 6. Common block reference (insertion bloc partagé)

**Placement** : avant la FAQ, ou dans "autres sujets".
**Usage** : insérer un bloc réutilisable (ex: "Articles extérieur", "Villes populaires", "Autres sujets qui pourraient vous intéresser").

```json
{
  "_type": "section",
  "internalTitle": "villes",  // ou "autres-articles" / "articles-lies"
  "rows": [
    {
      "_type": "commonBlockReference",
      "_key": "cbr-villes",
      "_ref": "[id du common block document]"
    }
  ]
}
```

**Common blocks connus** (à vérifier/enrichir) :
- Sommaire : `fdbb66e5-7c8a-4251-a426-7a46a3c4374a`
- Articles extérieur : à identifier
- Villes populaires : à identifier

**Process pour trouver un common block ID** :
```groq
*[_type == "commonBlock" && name match "*articles*"]{_id, name, title}
```

---

## 7. Section source (Sources & Références + À propos) 🔴 CRITIQUE GEO

**Placement** : toujours en dernier avant le CTA final.
**internalTitle** : `source` (pas `about` — c'est la convention dans l'article reparation-store)
**🚨 Règle absolue** : chaque source DOIT contenir un `externalLink` markDef. Sans lien, la section n'a aucune valeur pour GEO (Generative Engine Optimization).

```json
{
  "_type": "section",
  "internalTitle": "source",
  "rows": [
    {
      "_type": "columns",
      "size": 2,
      "columns": [
        {
          "_type": "contentBlock",
          "content": [
            {"_type": "block", "style": "h1", "children": [{"_type": "span", "text": "Sources & Références"}]},
            {
              "_type": "block",
              "style": "normal",
              "listItem": "bullet",
              "level": 1,
              "children": [
                {"_type": "span", "text": "Service Public — [titre de la page source]", "marks": ["[mark-key]"]}
              ],
              "markDefs": [
                {
                  "_type": "externalLink",
                  "_key": "[mark-key]",
                  "blank": true,
                  "href": "https://www.service-public.fr/..."
                }
              ]
            }
            // ... 4-6 sources minimum, TOUTES avec externalLink
          ]
        },
        {
          "_type": "contentBlock",
          "content": [
            {"_type": "block", "style": "h3", "children": [{"_type": "span", "text": "À propos de cet article"}]},
            {
              "_type": "block",
              "style": "normal",
              "children": [
                {"_type": "span", "text": "Auteur ", "marks": ["strong"]},
                {"_type": "span", "text": ": Guillaume T\n Dernière mise à jour : [date]", "marks": []}
              ]
            },
            {
              "_type": "block",
              "style": "normal",
              "children": [{"_type": "span", "text": "[disclaimer sur tarifs indicatifs, devis recommandé...]"}]
            }
          ]
        }
      ]
    },
    {
      "_type": "cta",
      "route": {"_type": "reference", "_ref": "fdbb66e5-7c8a-4251-a426-7a46a3c4374a"},
      "title": "Revenir au sommaire",
      "type": "arrow"
    }
  ]
}
```

**🚨 Les 4-6 sources obligatoires par défaut** pour les articles prix/guide :
1. **Service-Public.fr** — règles légales (TVA, attestations) → `https://www.service-public.fr/...`
2. **CAPEB ou FFB** — données artisans/tarifs → `https://www.capeb.fr` / `https://www.ffbatiment.fr`
3. **ANAH ou France Rénov'** — aides — si pertinent → `https://www.anah.gouv.fr`
4. **Norme technique** (AFNOR, NF, EN) — si pertinent → `https://www.afnor.org`
5. **Source fabricant référence** (IKEA, Castorama, Brico Dépôt, Grohe, etc.) → site officiel
6. **Études ou observatoires** sectoriels (IFOP, CSA, INSEE, Batiactu) → URL spécifique

---

## 8. Ordre type d'un article SEO (ordre canonique)

```
1. menu (breadcrumb)
2. heroV2 (avec asset._ref Fix 1)
3. resume (2 cols image + chiffres — Template #1)
4. sommaire (commonBlockReference ou 2 cols — Template #2 ou #6)
5. Sections corps principal (H2/H3 avec contentBlock + table)
   - en-bref (optionnel, tableau synthétique)
   - Section(s) tableau prix au m²/poste/type
   - Section(s) précision 2 cols (Template #3)
6. photos (tileList 4+ tiles — Template #4)
7. Section(s) conseils/astuces
8. FAQ (10 Q/A avec h3 + blockquote)
9. professionnel (2-3 cols contentBlock — Template #3 variante)
10. autres-articles ou villes (commonBlockReference — Template #6)
11. projet (tileList 4 étapes + CTA — Template #5)
12. source (Sources avec externalLinks OBLIGATOIRES + À propos — Template #7)
13. cta final (Template #5 variante)
```

---

## Règles d'application dans sanity-page-build

1. **Resume obligatoire** pour tout article prix/guide (pattern #1)
2. **Photos** : au moins 4 tiles si article > 1500 mots
3. **Sources** : au moins 4 sources avec externalLinks — **aucune exception**
4. **Common block** : utiliser pour "autres articles" plutôt que rédiger une section manuelle
5. **CTA** : toujours 2 CTA dans l'article (projet + cta final)
6. **size: 2** explicite sur tous les `columns` à 2 colonnes (sinon rendu peut être mal)

---

## Checklist rapide pour seo-agent

- [ ] Resume avec image + chiffres gras (au moins 5 bullets strong)
- [ ] Tile list photos avec ≥ 4 images 750×750 (via Fix 1 stratégie 2)
- [ ] CTA "Démarrer un projet" avec `type: button_variant` + route devis
- [ ] Common block reference pour articles liés (pas de section manuelle)
- [ ] Source section avec ≥ 4 externalLinks (Service Public, CAPEB/FFB, ANAH, fabricant)
- [ ] CTA final "Revenir au sommaire" avec `type: arrow`

---

*Templates extraits et validés GT — 2026-04-21*
