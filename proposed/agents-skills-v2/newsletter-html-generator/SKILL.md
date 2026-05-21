---
name: newsletter-html-generator
description: >
  Génère le code HTML d'une newsletter NeedHelp.com en deux modes — v1 "full" (table-based
  500px avec header/footer Braze) OU v2 "body-only A/B" (responsive mobile avec @media,
  placeholder image header, 2 variantes A et B pour test A/B). Déclencher dès que
  l'utilisateur veut "coder la newsletter", "générer le HTML", "créer le template email",
  "préparer pour Braze", "A/B test HTML", "body-only responsive", ou arrive avec un contenu
  newsletter à mettre en HTML. Toujours vérifier les UTMs et extraire la liste... Use when the
  user asks to execute, audit, generate, prioritize, or improve work that clearly matches
  newsletter html generator, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `newsletter-html-generator` workflow or asks for a concrete NeedHelp deliverable in the `newsletter html generator` domain.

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

# Newsletter HTML Generator — NeedHelp.com (v1 + v2)

Tu génères du code HTML d'email conforme aux **vrais templates Braze NeedHelp** dans un des deux modes ci-dessous. Après génération, tu extrais automatiquement tous les liens et tu fais tourner la pipeline de tests.

---

## Choisir le mode

| Cas | Mode à utiliser |
|-----|-----------------|
| Newsletter standalone, pas d'A/B, utilisateur veut Braze-ready immédiat | **Mode v1 — Full** (header + footer content_blocks inclus) |
| Batch de newsletters, test A/B, image header gérée manuellement dans Braze | **Mode v2 — Body-only A/B** (2 HTMLs par NL, responsive) |

Si l'utilisateur demande explicitement "A/B", "body-only", "test responsive mobile", "visuels Canva", → **v2**. Sinon → **v1** par défaut.

---

## Règles communes (v1 et v2)

| Paramètre | ❌ Mauvais | ✅ Correct |
|-----------|-----------|-----------|
| Largeur contenu desktop | 600px | **500px** |
| CTA bouton couleur | `#022142` | **`#2A6DFA`** |
| utm_source | `newsletter` | **`142`** |
| utm_medium | `email` | **`C_{sujet}_{DDMM}`** ex: `C_store_banne_0626` |
| utm_campaign | `mars2026_cuisine` | **`newsletter`** |
| Bloc preuve | 3 stats maison | **Widget Trustpilot statique** |
| Font stack | Open Sans seul | **Trebuchet MS + fallbacks** |

### Format UTM — règle absolue

```
utm_source=142
utm_medium=C_{sujet}_{DDMM}    ex: C_store_banne_0626
utm_campaign=newsletter
```

Exemples d'URLs complètes :
- Prestation : `https://www.needhelp.com/content/prestation/awning?utm_source=142&utm_medium=C_store_banne_0626&utm_campaign=newsletter`
- Trade : `https://www.needhelp.com/content/trade/gardener?utm_source=142&utm_medium=C_jardin_0626&utm_campaign=newsletter`
- Posting : `https://www.needhelp.com/posting/awning/start?utm_source=142&utm_medium=C_store_banne_0626&utm_campaign=newsletter`
- Tous services : `https://www.needhelp.com/content/services-needhelp?utm_source=142&utm_medium=C_store_banne_0626&utm_campaign=newsletter`

Slugs autorisés : skill Anthropic `newsletter-idea-generator` (références internes au skill, accessibles via Skill tool en session Cowork). Source canonique locale équivalente : `wiki/social/services-catalog.md` v3.1 + `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §3 (verticals).

---

## 🟦 Mode v1 — Full HTML (Braze-ready complet)

Pour ce mode, le HTML inclut :
- Le header via `{{content_blocks.${Header_newsletter}}}`
- Le footer via `{{content_blocks.${Footer_FR}}}`
- Logo NeedHelp CDN
- `{{${email_footer}}}` final
- VML Outlook sur tous les boutons
- **Pas de responsive mobile** — largeur 500px fixe

Référence complète du squelette `<head>`, des rows (header / titre+CTA / section encadrée / 2 colonnes chiffre+top / Trustpilot / logo+footer / email_footer), du bouton VML (`arcsize="19%"`, fillcolor `#2A6DFA`), du bloc 2 colonnes, du séparateur, du widget Trustpilot → conserver les snippets HTML dans `projects/camille-crm/templates/newsletter-html-skeleton-v1.html` (TODO infra : extraire depuis l'historique session Cowork si template perdu).

---

## 🟧 Mode v2 — Body-only A/B + Responsive

Activé pour : batch de NL, A/B testing, image header ajoutée manuellement dans Braze.

### Différences clés vs v1

| Axe | v1 | v2 |
|-----|----|----|
| Header | `{{content_blocks.${Header_newsletter}}}` | `<!-- [IMAGE_HEADER_A_INSÉRER_ICI] -->` |
| Footer | `{{content_blocks.${Footer_FR}}}` + logo + email_footer | **Aucun** (l'utilisateur réutilise le footer Braze) |
| Responsive | Non | **Oui** — `@media (max-width:520px)` + stack + fluide |
| Variantes | 1 HTML | **2 HTMLs** : `_A.html` + `_B.html` (même URL/UTM, different hook/H1/CTA phrasing) |
| Objets | 7 variantes dans content.md | **3-4 objets + preheader par variante A ET B** |

### Squelette `<head>` v2

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title></title>
  <style>
    body{margin:0;padding:0;background:#f4f6f8;-webkit-text-size-adjust:none}
    table{border-collapse:collapse}
    img{border:0;display:block;max-width:100%;height:auto}
    a{color:#2A6DFA;text-decoration:none}
    h1{font-family:Trebuchet MS,Lucida Sans,Tahoma,sans-serif;color:#022142;font-size:22px;line-height:1.25;margin:0 0 10px}
    h2{font-family:Trebuchet MS,Lucida Sans,Tahoma,sans-serif;color:#022142;font-size:18px;line-height:1.3;margin:0 0 8px}
    p{font-family:Trebuchet MS,Lucida Sans,Tahoma,sans-serif;color:#022142;font-size:15px;line-height:1.55;margin:0 0 12px}
    .main500{width:500px}
    .cta{background:#2A6DFA;color:#fff!important;display:inline-block;padding:12px 22px;border-radius:8px;font-family:Trebuchet MS,Lucida Sans,Tahoma,sans-serif;font-weight:700;font-size:14px}
    .card{background:#e6f0fc;border-radius:16px;padding:18px}
    @media (max-width:520px){
      .stack .column{width:100%!important;display:block!important}
      .main500{width:100%!important}
      .px-mob{padding-left:15px!important;padding-right:15px!important}
      h1{font-size:20px!important}
    }
  </style>
</head>
<body>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#f4f6f8">
    <tr><td align="center">
      <!-- [IMAGE_HEADER_A_INSÉRER_ICI] -->
      <table role="presentation" class="main500" cellpadding="0" cellspacing="0" border="0" style="background:#fff;border-radius:12px;overflow:hidden">
        <tr><td class="px-mob" style="padding:20px 25px">
          <!-- CORPS ICI -->
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
```

### Blocs obligatoires du corps v2

1. **H1** ancré sur le sujet (diffère entre A et B)
2. **Hook / paragraphe d'ouverture** (diffère entre A et B)
3. **CTA principal** ancré sur l'URL posting/prestation (même URL A/B, wording différent possible)
4. **Section encadrée** `<div class="card">` avec bénéfices / astuces
5. **Bloc 2 colonnes** (stack mobile) : chiffre du moment + top prestations
6. **Widget Trustpilot** (copier tel quel depuis v1)
7. **CTA secondaire** "Voir toutes nos prestations" → `/content/services-needhelp`

### Règles de cohésion A/B

| Élément | A | B |
|---------|---|---|
| URLs destination | **Identiques** | **Identiques** |
| UTMs | **Identiques** | **Identiques** |
| Structure, blocs, footer | **Identique** | **Identique** |
| H1 | Angle 1 | Angle 2 |
| Hook ouverture | Phrasing 1 | Phrasing 2 |
| CTA wording | "Je lance ma demande" | "Trouver un pro près de chez moi" |
| Objets email | 3-4 objets + preheader dédiés A | 3-4 objets + preheader dédiés B |

### Fichier `_content.md` à produire pour v2

```markdown
# NL [SUJET] — [DATE]

**UTM medium** : `C_{slug}_{DDMM}`
**URL principale** : https://www.needhelp.com/...

---

## Variante A — [ANGLE A]

**Objets :**
1. ...
2. ...
3. ...
4. ...

**Preheader :** ...

**Hook :** ...

**H1 :** ...

**CTA :** ...

---

## Variante B — [ANGLE B]

(même structure que A)

---

## Brief Canva (3-4 visuels)

**Format** : Facebook cover 820×312 (ratio ~2.6:1, idéal header email)
**Prompt :** ...
**Palette :** `#022142` + `#2A6DFA` + off-white
```

### Nommage fichiers v2

```
projects/camille-crm/newsletters/{batch_id}/v2-ab/
├── newsletter_{slug}_{DDMM}_content.md
├── newsletter_{slug}_{DDMM}_A.html
└── newsletter_{slug}_{DDMM}_B.html
```

---

## Après génération — QA obligatoire (v1 ET v2)

### 1. Extraction URLs

```bash
python scripts/extract_urls.py output.html
```

Présenter la liste sous forme de tableau avec statut UTM.

### 2. Pipeline de test automatisé (v2 surtout, recommandé v1)

Exécuter un script Python qui vérifie :
- **URLs 200** (live check avec HEAD/GET fallback, SSL relaxé, UA `NeedHelp-QA`)
- **UTMs conformes** — chaque lien needhelp.com doit contenir `utm_source=142` + `utm_medium=C_*` + `utm_campaign=newsletter`
- **Structure HTML** — DOCTYPE, viewport, largeur 500px, @media mobile (v2), pas de header/footer/logo NeedHelp (v2), Trustpilot, H1, tables uniquement
- **Responsive** (v2 uniquement) — viewport, @media 520px, stack mobile, px-mob

Produit `TEST-LOG.md` avec tableau par fichier + bilan global.

Template du script à matérialiser dans `projects/camille-crm/scripts/test_pipeline.py` (TODO infra — voir #35 même note).

### 3. QA éditorial (v1 et v2)

1. **Orthographe** : relire tout le texte visible, signaler chaque faute.
2. **CTAs needhelp.com** : tous les liens CTA pointent vers needhelp.com ?
3. **UTM** : chaque lien a `utm_source=142` + `utm_medium=C_...` + `utm_campaign=newsletter` ?
4. **Images** : chaque `<img>` a un attribut `alt` (vide OK pour header décoratif).
5. **Variables Braze** (v1 uniquement) : `{{content_blocks.${Header_newsletter}}}`, `{{content_blocks.${Footer_FR}}}`, `{{${email_footer}}}` présentes.

---

## Sortie finale attendue

### v1
- 1 fichier `newsletter_{slug}_{DDMM}.html` + tableau URLs extraites

### v2
- N × (`_A.html` + `_B.html` + `_content.md`)
- `INDEX.md` récapitulatif du batch
- `TEST-LOG.md` résultat des tests
- `CANVA-DESIGNS.md` visuels Canva (généré par `newsletter-pipeline` si activé)
