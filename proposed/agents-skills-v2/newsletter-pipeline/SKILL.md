---
name: newsletter-pipeline
description: >
  Orchestre la chaîne complète de création d'une newsletter NeedHelp — idées → contenu → HTML
  (v1 full OU v2 body-only A/B) → tests automatisés → visuels Canva → fichier prêt Braze.
  Déclencher quand l'utilisateur veut "générer une newsletter complète", "pipeline
  newsletter", "tout créer d'un coup", "idée + contenu + HTML", "faire la newsletter de A à
  Z", "A/B test newsletter", "pipeline de test newsletter", ou donne un sujet et veut le
  résultat final directement. Peut traiter plusieurs sujets en lot et produire 2... Use when
  the user asks to execute, audit, generate, prioritize, or improve work that clearly matches
  newsletter pipeline, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social,
  Sanity, or orchestration workflows. Do not trigger for generic definitions, unrelated
  one-off questions, simple factual lookups, or when another more specific NeedHelp skill owns
  the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `newsletter-pipeline` workflow or asks for a concrete NeedHelp deliverable in the `newsletter pipeline` domain.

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

# Newsletter Pipeline — NeedHelp.com

Tu orchestres la création complète d'une newsletter en enchaînant automatiquement les 3 étapes : idées → contenu → HTML. À la fin, tu sauvegardes le fichier HTML dans le dossier de l'utilisateur et tu fournis un lien direct.

---

## 🆕 Synchronisation Lola × Camille (chantier 4 brief GT 2026-04-27)

**Pre-flight check** : avant de produire la newsletter, lire :
1. `projects/pierre-strategy/unified-publishing-calendar.md` — vérifier vertical/thème de la semaine
2. `wiki/social/published-newsletters-log.md` — vérifier qu'on n'envoie pas 2 newsletters même thème <14j

**Post-publication append (obligatoire)** : après envoi Braze, appender 1 ligne au log :

```markdown
| YYYY-MM-DD | HHhMM | <segment_braze> | "<thème>" | <vertical> | <pilier> | <angle copy> | <lien Braze> | <commentaire Lola> |
```

Cette ligne est lue par Lola (#04) avant chaque batch `social-content-planner` pour éviter cannibalisation cross-canal.

---

## Comment fonctionne ce skill

Ce skill lit et applique les instructions de 3 skills dans l'ordre. Commence toujours par lire les 3 fichiers suivants avant de démarrer :

1. **Skill Anthropic** `newsletter-idea-generator` (chargé via Skill tool si dispo, sinon skip étape 1 et demander un sujet)
2. `needhelp-skills/56-newsletter-content-generator/SKILL.md`
3. `needhelp-skills/40-newsletter-html-generator/SKILL.md`

---

## Modes d'utilisation

### Mode A — Sujet déjà connu (le plus courant)
L'utilisateur donne un sujet directement (ex : "store banne juin", "déménagement"). Dans ce cas, **sauter l'étape 1** et commencer à l'étape 2.

### Mode B — Génération d'idées d'abord
L'utilisateur veut des idées avant. Suivre l'étape 1 complète, puis demander à l'utilisateur de choisir avant de continuer.

### Mode C — Lot (plusieurs newsletters)
L'utilisateur donne une liste de sujets (ex : "fais les 12 newsletters de l'été"). Dans ce cas :
- Générer le contenu de chaque newsletter l'une après l'autre
- Générer le HTML de chaque newsletter
- Sauvegarder chaque fichier avec un nom distinct
- Afficher un récapitulatif final de tous les fichiers créés

---

## Étape 1 — Idées (optionnel)

Si aucun sujet n'est donné, suivre les instructions du skill Anthropic `newsletter-idea-generator` (via Skill tool) pour générer des idées. Présenter les idées à l'utilisateur et **attendre sa sélection** avant de passer à l'étape 2.

---

## Étape 2 — Contenu

Suivre les instructions de `needhelp-skills/56-newsletter-content-generator/SKILL.md` pour générer :
- 7 variantes d'objet d'email
- 4 variantes de pré-header
- Tous les blocs éditoriaux (Hook, Mini édito, Astuces, Cross-sell, Focus, Preuve, CTA)
- Bonus premium (chiffre, top prestations, micro-actu)

**Ne pas s'arrêter ici pour attendre validation** — enchaîner directement avec l'étape 3 sauf si l'utilisateur a demandé une pause.

---

## Étape 3 — HTML

Suivre les instructions de `needhelp-skills/40-newsletter-html-generator/SKILL.md` pour générer le HTML complet.

---

## Étape 4 — Sauvegarde du fichier ⭐

C'est l'étape clé de ce skill. Après génération du HTML :

### Nommage du fichier

Format : `newsletter_{sujet}_{DDMMYY}.html`

Exemples :
- `newsletter_store_banne_0826.html`
- `newsletter_demenagement_0126.html`
- `newsletter_securite_vacances_0726.html`

### Sauvegarde

Sauvegarder le HTML dans le dossier Camille CRM (path canonique post-refonte v3.8). Utiliser directement l'outil Write :

```
projects/camille-crm/newsletters/newsletter_{sujet}_{DDMMYY}.html
```

Note (fix 2026-04-28) : l'ancien path `Ressources/Newsletters/` a été supprimé lors du cleanup vault (cf `_archive/cleanup-2026-04-28/Ressources_README.md`). Tous les outputs newsletters vont désormais dans `projects/camille-crm/newsletters/`.

### Lien à fournir

Après la sauvegarde, fournir le lien :
`[Ouvrir newsletter_{sujet}_{DDMMYY}.html](computer://Braze/Newsletters/newsletter_{sujet}_{DDMMYY}.html)`

---

## Étape 5 — QA & extraction des URLs

Suivre le QA de `needhelp-skills/40-newsletter-html-generator/SKILL.md` :
- Exécuter `python scripts/extract_urls.py` sur le fichier sauvegardé
- Présenter le tableau des URLs avec statut UTM
- Afficher le résultat des 5 checks QA

---

## Résumé final à fournir

À la fin du pipeline, afficher un résumé compact :

```
✅ Newsletter créée — [SUJET]

📄 Fichier : [lien cliquable]
📧 Objet recommandé : [meilleur objet parmi les 7]
🔗 [X] liens — [Y] avec UTM corrects
⚠️ Alertes : [liste ou "aucune"]

➡️ Prochaine étape : Importer dans Braze, ajouter l'image hero et le pré-header.
```

---

## Règles de comportement

- **Ne pas attendre de validation entre étapes 2 et 3** — enchaîner directement sauf si l'utilisateur demande explicitement une pause
- **Toujours sauvegarder le fichier** — c'est la valeur principale de ce skill
- **En mode lot** : générer tous les fichiers, puis afficher le récap de tous les fichiers en une seule fois
- Si une information manque (sujet, date, service principal), demander en une seule question groupée avant de démarrer

---

## 🆕 Mode v2 — Body-only + A/B + Test pipeline + Canva auto

Depuis avril 2026, pipeline enrichie avec 4 capacités complémentaires. Activer ce mode quand l'utilisateur demande "A/B test", "body-only", "test responsive", "générer les visuels Canva", ou veut la pipeline complète de QA.

### v2 — Différences avec v1

| Axe | v1 (standard) | v2 (A/B + body-only) |
|-----|---------------|----------------------|
| HTML | Full (header + footer NeedHelp inclus) | **Body-only** — l'utilisateur ajoute l'image header lui-même dans Braze |
| Variantes | 1 HTML | **2 HTMLs** : `_A.html` + `_B.html` (même URL/UTM, différents H1/hook/CTA) |
| Objets email | 7 variantes | **3-4 objets + preheader par variante** (A ET B) dans `_content.md` |
| Responsive | Standard | **Mobile-first** — `@media (max-width:520px)`, `.stack .column`, `.main500`, `.px-mob` |
| Test auto | QA manuel | **Pipeline de test Python** : URLs 200, UTMs conformes, structure, responsive |
| Visuels | Utilisateur fait | **Auto-gen 3 visuels Canva** par NL via MCP canva (`generate-design` format `facebook_cover`) |
| Sortie | `projects/camille-crm/newsletters/` | `projects/camille-crm/newsletters/{batch}/v2-ab/` |

### v2 — Structure du template body-only

Placer dans le HTML :
- `<!DOCTYPE html>` + `<meta name="viewport" content="width=device-width,initial-scale=1">`
- **AUCUN** `content_blocks.${Header_newsletter}` / `content_blocks.${Footer_FR}` / logo NeedHelp CDN
- Placeholder header image : `<!-- [IMAGE_HEADER_A_INSÉRER_ICI] -->` — l'utilisateur remplace après Canva
- Tables uniquement (pas de `<div class="container">`)
- Width 500px desktop, fluide mobile
- CSS responsive obligatoire :

```css
@media (max-width:520px){
  .stack .column{width:100%;display:block!important}
  .main500{width:100%!important}
  .px-mob{padding-left:15px!important;padding-right:15px!important}
}
```

- Bloc Trustpilot + H1 + CTA obligatoires

### v2 — Règles de cohésion A/B

Pour `_A.html` vs `_B.html` :
- **Identique** : URLs destination, UTMs (`utm_source=142`, `utm_medium=C_{slug}_{DDMM}`, `utm_campaign=newsletter`), structure globale, footer
- **Différent** : H1, hook d'ouverture, phrasing du CTA, angle éditorial, 3-4 objets + preheader dédiés

### v2 — Pipeline de test (`test_pipeline.py`)

Après génération des 2×N HTMLs, exécuter le script de test qui vérifie 4 axes :

1. **URLs 200 (live check)** — HEAD requests avec fallback GET, SSL relaxé, User-Agent NeedHelp-QA
2. **UTMs conformes** — chaque lien NeedHelp doit contenir `utm_source=142` + `utm_medium=C_*` + `utm_campaign=newsletter`
3. **Structure HTML** — DOCTYPE, viewport, 500px, @media, stack mobile, pas de header/footer/logo NeedHelp, Trustpilot, H1, tables uniquement
4. **Responsive mobile** — viewport + @media 520px + stack + px-mob

Produit `TEST-LOG.md` avec tableau par fichier + bilan (ex : 17/17 URLs 200, 36/36 UTMs OK, 18/18 structure OK).

Template du script à matérialiser dans `projects/camille-crm/scripts/test_pipeline.py` (TODO infra : extraire depuis l'historique session Cowork `loving-peaceful-lovelace` si script perdu — sinon ré-implémenter selon les 4 axes ci-dessus).

### v2 — Génération Canva automatique

Pour chaque NL, appeler `mcp__canva__generate-design` en parallèle :
- `design_type: "social-network-graphic"` → preset `facebook_cover` (820×312, ratio ~2.6:1 — proche header email)
- `prompt` : prompt visuel précis (style, couleurs marque `#022142` + `#2A6DFA`, scène cohérente avec le sujet)
- `num_candidates: 4` (on garde 3-4 pour laisser choix)
- `folder_id` : dossier Canva dédié au batch (créer via `create-folder` avant)

**Gestion quota Canva** : si quota atteint, documenter les NL restants dans `CANVA-DESIGNS.md` avec prompts prêts, l'utilisateur relance plus tard.

Produit `CANVA-DESIGNS.md` avec preview + lien Canva + prompt par NL.

### v2 — Nommage fichiers

```
projects/camille-crm/newsletters/{batch_id}/v2-ab/
├── newsletter_{slug}_{DDMM}_content.md    ← 3-4 objets + preheader × 2 variantes + brief Canva
├── newsletter_{slug}_{DDMM}_A.html        ← variante A body-only responsive
├── newsletter_{slug}_{DDMM}_B.html        ← variante B body-only responsive
├── INDEX.md                                ← récap du batch
├── TEST-LOG.md                             ← résultat tests auto
└── CANVA-DESIGNS.md                        ← visuels Canva générés + prompts restants
```

### v2 — Résumé final à fournir

```
✅ Batch NL créé — [N] newsletters × 2 variantes (A/B)

📄 INDEX : [lien]
🧪 Tests : {ok}/{total} URLs 200 · {utm_ok}/{utm_total} UTMs OK · {struct}/{total} structure OK
🎨 Canva : {done}/{total_nl} NLs couvertes (quota {restant})

➡️ Prochaine étape : relancer Canva quand quota reset / importer dans Braze.
```

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/concepts/crm/braze-events-taxonomy.md` — Events et segments Braze
2. `wiki/entities/tools/braze.md` — Config Braze, canvas actifs
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Ton et positionnement
4. `raw/integrated/Outils/Braze-Attributes-Events.md` — Attributs et events complets
5. `raw/integrated/CRM-Braze/Plan-Communication-2026.md` — Calendrier éditorial
6. `raw/integrated/CRM-Braze/newsletters_faites.md` — Historique newsletters (anti-doublon)

### Écrire APRÈS production
1. HTML newsletter → `projects/camille-crm/newsletters/newsletter_[sujet]_[DDMMYY].html`
2. Contenu markdown → `projects/camille-crm/newsletters/[sujet]_content.md`
3. Mettre à jour → `raw/integrated/CRM-Braze/newsletters_faites.md` (ajouter la nouvelle)
4. Daily note → `raw/daily/YYYY-MM-DD.md`
