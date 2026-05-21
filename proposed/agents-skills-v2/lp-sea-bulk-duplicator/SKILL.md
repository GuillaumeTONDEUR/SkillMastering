---
name: lp-sea-bulk-duplicator
description: >
  Orchestrateur bulk pour dupliquer le template canonique LP SEA `lp/montage-meuble` en N
  drafts Sanity, 1 par keyword. Prend en input une liste de keywords (markdown ou CSV),
  enchaîne pricing-research → copy hero → FAQ → image lookup → content-injector →
  link-validator → create draft Sanity. Force noIndex (asset SEA pur). Output : log bulk avec
  todos GT (modif image / re-check liens / publier / intégrer Adwords). Déclencher quand
  l'utilisateur dit "bulk LP SEA", "duplique landing SEA", "génère N landings SEA",... Use
  when the user asks to execute, audit, generate, prioritize, or improve work that clearly
  matches lp sea bulk duplicator, especially NeedHelp growth, SEO, Ads, CRM, data,
  marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `lp-sea-bulk-duplicator` workflow or asks for a concrete NeedHelp deliverable in the `lp sea bulk duplicator` domain.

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

# 🚀 LP SEA Bulk Duplicator — Skill #70

> Orchestrateur P11 — duplique en bulk le template `lp/montage-meuble` pour générer N landing pages SEA distinctes (1 par keyword), avec maximum de variabilité (prix + FAQ + sections adaptés au service).

---

## Quand déclencher

- GT fournit une liste de keywords/services pour générer un lot de LP SEA
- Phase de migration des 169 LPs SEA existantes vers le template canonique
- Nouveau cluster de keywords Ads à activer (besoin d'1 LP par keyword)

**Ne PAS déclencher pour** :
- Page partenaire pureplayer → utiliser skill #05 `partner-page-duplicator`
- Article SEO long (informationnel) → utiliser skill #36 `seo-qat-writer`
- Optimisation d'1 LP existante → utiliser skill #54 `landing-page-optimizer`

---

## Input attendu

Fichier markdown ou CSV avec 1 keyword par ligne. Colonnes :

| Colonne | Required | Exemple |
|---|---|---|
| `keyword` | ✅ | `pose cuisine ikea` |
| `service_slug` | ✅ | `kitchen-installation` (depuis `prestation-mapping-canonical.csv`) |
| `category` | ⚠️ déduit si absent | `Cuisine` → mapping `pageCategory._ref` |
| `prix_depart` | ⚠️ déduit si absent | `150` (€) — sinon recherche via skill #71 |
| `persona` | optionnel | `propriétaire pressé` |
| `keyword_ads_target` | optionnel | keyword exact à associer dans la campagne Ads (utilisé dans le todo final) |

Si `service_slug` manquant : matching fuzzy sur le keyword vs colonne `Prestation` du CSV mapping. Si pas de match confiant → skip + log warning.

---

## Pipeline (9 STEPS par keyword)

```
STEP 1  parse keyword + check unicité slug Sanity
        → query GROQ : *[_type=="page" && slug.current == "lp/<slug>"]
        → si existe : SKIP + log "slug déjà existant"

STEP 2  map pageCategory
        → lookup dans `fixtures/page-categories-architecture.csv`
        → résoudre `_ref` via query Sanity sur la catégorie

STEP 3  → invoque #71 lp-sea-pricing-researcher
        input: service_slug + keyword + persona
        output: tableau prix par variante (3-6 lignes typiques)

STEP 4  → invoque #07 landing-page-copywriter (mode SEA)
        input: service + keyword + persona + prix_depart
        output: hero (title/subtitle/content/searchBar.placeholderLabel) + cta.title

STEP 5  → invoque #72 lp-sea-faq-builder
        input: service_slug + keyword + persona + prix
        output: 10 Q/A SEA-axées format JSON Sanity-ready

STEP 6  image lookup
        → cherche dans `prestation-mapping-canonical.csv` colonne "Images Sanity"
        → si trouvé : utilise l'asset Sanity existant
        → sinon FALLBACK : ref image montage-meuble (`image-773ae564f6d10fc8322e270a0b9fcdd43c0f6f3c-930x704-webp`)
        → ajoute todo GT "modif image" dans tous les cas

STEP 7  → invoque #73 lp-sea-content-injector
        input: fixture canonique + tous les outputs steps 2-6
        output: JSON Sanity complet, _key régénérés, _id nouveau UUID,
                slug = lp/<slug>, inSitemap = false (FORCÉ)

STEP 8  → invoque #74 lp-sea-link-validator
        input: JSON draft
        output: rapport hrefs/refs/CTA — bloque si erreur

STEP 9  create draft via MCP Sanity
        → mcp__...sanity__create_documents_from_json
        → en draft (préfixe `drafts.`)
        → append entrée dans log bulk
```

**Parallélisme** : limiter à 3 keywords concurrents (éviter rate limit Sanity + Anthropic).

---

## 🗂️ Vault Integration

### À lire au démarrage
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\lp-montage-meuble-reference.json` (template)
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\template-mapping.md` (règles constants/variables)
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\prestation-mapping-canonical.csv` (1083 prestations)
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\page-categories-architecture.csv`
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\pricing-catalogue-canonical.csv`
- `raw/integrated/Contexte/NeedHelp-Brand-Context.md` (TOV)

### Output principal
`D:\Codex\raw\outputs\sea-landings\YYYY-MM-DD_bulk-<run-id>.md`

Format par keyword :
```markdown
## [keyword]
- **Status** : ✅ draft prêt | ⚠️ skip slug existant | ❌ erreur
- **Slug** : `lp/<slug>`
- **Sanity ID** : `drafts.<uuid>`
- **Studio URL** : https://needhelp.sanity.studio/desk/page;<id>
- **Preview URL** : https://www.needhelp.com/content/lp/<slug> (no-index)
- **Keyword Ads cible** : <keyword exact>
- **Image utilisée** : <ref ou "fallback montage-meuble">
- **TODOs GT** :
  - [ ] Modifier image hero (placeholder via Canva)
  - [ ] Re-check liens (auto-vérifiés mais double œil GT)
  - [ ] Publier (bouton Sanity Studio)
  - [ ] Intégrer dans campagne Adwords sur keyword "<keyword>"
```

### Pointeur daily note
Append dans `raw/daily/YYYY-MM-DD.md` section "Pierre / ads-agent" : ligne 5-10 lignes pointant vers le log bulk.

---

## Modes d'exécution

### Mode `dry-run` (défaut au 1er run)
- Exécute steps 1-8 sans STEP 9 (pas de write Sanity)
- Génère le log bulk avec "DRAFT NOT CREATED (dry-run)" pour chaque entrée
- Permet à GT de valider les contenus avant prod

### Mode `prod`
- Exécute toute la pipeline incluant STEP 9
- Validation GT obligatoire AVANT lancement (1 approval pour le bulk entier, pas keyword par keyword)
- Sortie : drafts Sanity créés + log avec URLs Studio

---

## Garde-fous

1. **Toujours en draft** — JAMAIS publish direct. GT clique "Publier" manuellement après review.
2. **Toujours `inSitemap: false`** — forcé au content-injector, asset Ads pur.
3. **Slug unicité** — skip si slug existe déjà, log warning.
4. **Validation GT pré-bulk** — afficher count + sample 2-3 keywords avant lancement.
5. **Timeout par keyword** — 3 min max par keyword (skip + log si dépasse).
6. **Rollback** — log permet de retrouver tous les drafts créés pour suppression batch si besoin.

---

## Dépendances skills

| Skill | Rôle | Status |
|---|---|---|
| #71 `lp-sea-pricing-researcher` | Étude prix marché par service | À créer (livré 2026-04-23) |
| #07 `landing-page-copywriter` | Copy hero + USP réassurance | Existant — réutilisé en mode SEA |
| #72 `lp-sea-faq-builder` | 10 Q/A SEA-axées | À créer (livré 2026-04-23) |
| #73 `lp-sea-content-injector` | Assemble JSON Sanity | À créer (livré 2026-04-23) |
| #74 `lp-sea-link-validator` | Vérif tous hrefs/refs | À créer (livré 2026-04-23) |
| #04 `competitor-intel` | Benchmark prix marché (sub de #71) | Existant |
| #01 `needhelp-brand-context` | TOV obligatoire | Existant |
| MCP Sanity | Query + create draft | Branché |

---

## Owner & arbitrage

- **Run** : Pierre (ads-agent) — dispatch des keywords + validation pré-bulk
- **Maintenance skill** : dev (Codex prompt atomique)
- **Validation GT** : 1× par bulk avant publish, todos résiduels cochés au fil de l'eau
- **Tier d'exécution** : Tier 2 proposition — jamais d'auto-publish
