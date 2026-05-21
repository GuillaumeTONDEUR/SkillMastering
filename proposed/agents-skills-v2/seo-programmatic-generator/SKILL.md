---
name: seo-programmatic-generator
description: >
  Génère le contenu SEO des pages programmatiques ville × service pour NeedHelp. Déclencher
  quand l'utilisateur dit "génère les pages SEO", "pages programmatiques", "landing pages
  ville service", "contenu SEO ville", "page [service] [ville]", "batch SEO", ou uploade un
  CSV avec des combinaisons ville/service. Toujours charger needhelp-brand-context en
  parallèle. Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches seo programmatic generator, especially NeedHelp growth, SEO, Ads, CRM,
  data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `seo-programmatic-generator` workflow or asks for a concrete NeedHelp deliverable in the `seo programmatic generator` domain.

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

# SEO Programmatic Generator — NeedHelp

## Quand utiliser ce skill

Quand il faut créer ou mettre à jour les pages programmatiques du site NeedHelp, celles qui ciblent les requêtes de type "[service] [ville]" (ex: "plombier Lyon", "déménagement Paris").

> **Implémentation Python** : le Step 1 du pipeline programmatic est implémenté dans `projects/theo-seo/seo-llm/` (sources migrées 2026-04-28 depuis ancien `code-tools/GitLab`). Pipeline 3 steps documenté dans `wiki/concepts/seo/programmatic-seo-pipeline.md`. Ce skill (`#03`) = la **spec** ; `seo-llm/` = l'**exécution batch**.

## Dépendances

Charge `needhelp-brand-context` automatiquement pour le tone of voice et les données.

## Instructions

### Mode 1 — Page unique

L'utilisateur donne un service + une ville.

Produire :

**1. Meta title** (max 60 caractères)
Format : `[Service] à [Ville] — Pro vérifié | NeedHelp`
Variantes acceptées :
- `[Service] [Ville] : devis gratuit | NeedHelp`
- `Trouver un [service] à [Ville] | NeedHelp`

**2. Meta description** (max 155 caractères)
Doit contenir : le service, la ville, un bénéfice ("vérifiés", "devis gratuit", "rapidement"), et un CTA implicite.
Exemple : "Besoin d'un plombier à Lyon ? Recevez des devis gratuits de professionnels vérifiés près de chez vous. Intervention rapide."

**3. H1** (différent du meta title)
Format conversationnel : "Trouvez votre [service] à [Ville]" ou "Les meilleurs [pluriel du service] à [Ville]"

**4. Paragraphe d'introduction** (100-150 mots)
- Doit être UNIQUE pour chaque combinaison (pas de contenu dupliqué entre villes proches)
- Mentionner la ville naturellement (pas de keyword stuffing)
- Inclure : le besoin client, la solution NeedHelp, un chiffre si disponible (nb de prestataires, nb de missions réalisées)
- Terminer par un CTA soft ("Décrivez votre besoin en quelques clics")

**5. Section "Comment ça marche"** (3 étapes)
1. Décrivez votre besoin → 2. Recevez des devis de pros vérifiés → 3. Choisissez et planifiez

**6. FAQ** (4-5 questions en format schema markup)
Questions obligatoires :
- "Combien coûte un [service] à [Ville] ?" → réponse avec fourchette de prix si disponible, sinon "Les tarifs varient selon la complexité. Recevez un devis personnalisé gratuit."
- "Comment trouver un bon [service] à [Ville] ?" → réponse orientée NeedHelp (vérification, avis, comparaison de devis)
- "Quels sont les délais d'intervention pour un [service] à [Ville] ?" → réponse basée sur les données NeedHelp si disponibles

Questions variables selon la catégorie :
- Plomberie : "Faut-il un plombier pour [problème courant] ?"
- Déménagement : "Comment organiser son déménagement à [Ville] ?"
- Ménage : "Quel est le tarif horaire d'une femme de ménage à [Ville] ?"

**7. Schema markup FAQ** (JSON-LD)
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[question]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[réponse]"
      }
    }
  ]
}
```

**8. Internal links suggérés**
- Vers la catégorie parente : `/[service]`
- Vers les villes voisines : `/[service]/[ville-voisine-1]`, `/[service]/[ville-voisine-2]`
- Vers un article de blog lié si existant
- Vers d'autres services dans la même ville : `/[autre-service]/[ville]`

### Mode 2 — Batch (CSV)

L'utilisateur uploade un CSV avec colonnes possibles :
- `ville` (obligatoire)
- `service` (obligatoire)
- `prix_moyen` (optionnel — fourchette basse-haute)
- `nb_prestataires` (optionnel)
- `avis_exemple` (optionnel — verbatim anonymisé)
- `nb_missions` (optionnel — missions réalisées dans cette zone)

Pour chaque ligne, produire tous les éléments du Mode 1.

Output en format CSV ou tableau markdown avec colonnes :
`service | ville | meta_title | meta_description | h1 | intro | faq_1 | faq_2 | faq_3 | faq_4 | schema_json | internal_links`

### Règles de qualité SEO

1. **Anti-duplicate** : chaque introduction DOIT être unique. Ne pas réutiliser les mêmes phrases pour Lyon et Marseille. Varier les accroches, les angles, les formulations.
2. **Densité de mots-clés** : le mot-clé principal "[service] [ville]" doit apparaître 2-3 fois naturellement dans l'intro. Pas de keyword stuffing.
3. **Longueur des balises** : meta title ≤ 60 chars, meta description ≤ 155 chars. Vérifier systématiquement.
4. **Données réelles** : si des données NeedHelp sont fournies (prix, nb prestataires), les intégrer naturellement. Ne JAMAIS inventer de chiffres.
5. **Localisation** : mentionner des éléments locaux quand pertinent (quartiers, particularités de la ville) pour renforcer l'unicité.
6. **CTA** : chaque page doit guider vers l'action (poster une demande, recevoir des devis).

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/seo-registry.md` — Vérifier les mots-clés existants (anti-cannibalisation entre pages programmatiques et articles)
2. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Ton et positionnement
3. `raw/integrated/Outils/Sanity-CMS-Pages.md` — Structure URL Sanity

### Écrire APRÈS production
1. Pages générées → `projects/theo-seo/articles/programmatic/YYYY-MM-DD_[ville]_[service].md`
2. Registre SEO → ajouter les mots-clés dans `wiki/seo-registry.md` (1 ligne par page)
3. Daily note → `raw/daily/YYYY-MM-DD.md`
