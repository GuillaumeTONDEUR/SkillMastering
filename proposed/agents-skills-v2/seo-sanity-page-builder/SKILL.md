---
name: seo-sanity-page-builder
description: >
  Crée le contenu structuré pour des landing pages et pages SEO à publier via Sanity headless
  CMS. Optimisé pour réduire le CAC via le trafic organique. Déclencher quand l'utilisateur
  dit "page SEO", "landing page Sanity", "page pour Sanity", "contenu SEO", "nouvelle page",
  "page [service] [ville]", "Search Console", "améliorer le SEO", "réduire le CAC", "trafic
  organique", "page programmatique", "mots-clés à cibler". Use when the user asks to execute,
  audit, generate, prioritize, or improve work that clearly matches seo sanity page builder,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `seo-sanity-page-builder` workflow or asks for a concrete NeedHelp deliverable in the `seo sanity page builder` domain.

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

# SEO Sanity Page Builder — NeedHelp

## Quand utiliser ce skill

Pour créer du contenu optimisé SEO prêt à publier via Sanity, sans avoir besoin d'un dev. Le Growth Manager a accès au front de Sanity et peut modifier les pages — ce skill produit le contenu structuré à copier-coller.

## Dépendances

Charge `needhelp-brand-context`. Complète `seo-programmatic-generator` (batch) avec un focus sur la publication via Sanity et l'analyse Search Console.

## Contexte NeedHelp

- Sanity headless CMS : accès front uniquement (pas le backend/repos)
- Le Growth Manager peut créer/modifier des pages via l'interface Sanity
- Objectif : créer des pages qui rankent pour réduire le CAC (actuellement trop élevé)
- Concurrents forts en SEO → besoin de contenu différencié et de qualité
- Search Console connecté à BigQuery → données disponibles pour identifier les opportunités
- GTM server-side en place → le tracking est bon

## Instructions

### Mode 1 — Identifier les opportunités SEO (Search Console)

L'utilisateur uploade un export Search Console ou décrit ses positions actuelles.

```
## 🔍 Opportunités SEO — NeedHelp

### Quick wins (pages existantes à optimiser)
| Requête | Position actuelle | Clics | Impressions | CTR | Action |
|---------|------------------|-------|-------------|-----|--------|
| [requête] | #X | X | X | X% | [Optimiser le title pour améliorer le CTR — position 4-10 = quick win] |
| [requête] | #X | X | X | X% | [Enrichir le contenu — position 11-20 = presque en page 1] |

### Pages à créer (requêtes sans page dédiée)
| Requête | Volume estimé | Difficulté | Priorité | Type de page |
|---------|--------------|-----------|----------|-------------|
| "[service] [ville]" | X | 🟢🟡🔴 | 1 | Landing ville × service |
| "combien coûte [service]" | X | 🟢🟡🔴 | 2 | Guide de prix |
| "comment [action]" | X | 🟢🟡🔴 | 3 | Article conseil |

### Concurrents qui rankent
| Requête cible | #1 actuel | #2 | #3 | Angle pour NeedHelp |
|---------------|-----------|----|----|-------------------|
| [requête] | [concurrent] | [concurrent] | [concurrent] | [Ce que NeedHelp peut apporter de différent : données de prix réelles, avis, prestataires vérifiés] |
```

### Mode 2 — Créer une page SEO complète

L'utilisateur donne : mot-clé cible + type de page (landing, guide de prix, article conseil).

Produire le contenu structuré, prêt à copier dans Sanity :

```
## 📄 Page SEO — "[Mot-clé cible]"
**Type** : [Landing ville×service / Guide de prix / Article conseil]
**URL suggérée** : needhelp.com/[slug]

### Balises
- **Title** : [max 60 chars — mot-clé + bénéfice + NeedHelp] (XX chars)
- **Meta description** : [max 155 chars — mot-clé + valeur + CTA implicite] (XXX chars)
- **H1** : [différent du title — plus naturel/conversationnel]

### Structure du contenu

**Intro** (100-150 mots)
[Paragraphe d'accroche — identifier le besoin, rassurer, introduire NeedHelp comme solution]
[Intégrer le mot-clé naturellement dans les 2 premières phrases]

**H2 : [Section 1 — Ex: "Combien coûte un [service] à [ville] ?"]**
[200-300 mots — répondre à la question principale avec des données NeedHelp si disponibles]
[Tableau de prix si pertinent]

**H2 : [Section 2 — Ex: "Comment trouver un bon [professionnel] ?"]**
[150-200 mots — conseils pratiques, mentionner la vérification NeedHelp]

**H2 : [Section 3 — Ex: "Comment ça marche avec NeedHelp"]**
[100-150 mots — 3 étapes, CTA]

**H2 : FAQ** (schema markup)
[4-5 questions/réponses — cibler les "People Also Ask" de Google]

**CTA final**
[Headline de clôture + bouton + ligne de réassurance]

### Maillage interne
| Ancre | Lien vers | Raison |
|-------|----------|--------|
| [texte d'ancre naturel] | /[page-catégorie] | Silo catégorie |
| [texte d'ancre] | /[page-ville-voisine] | Maillage géo |
| [texte d'ancre] | /blog/[article-lié] | Profondeur |

### Schema markup (JSON-LD)
[FAQ schema + LocalBusiness si pertinent + BreadcrumbList]

### Checklist avant publication Sanity
- [ ] Title ≤ 60 chars
- [ ] Meta description ≤ 155 chars
- [ ] H1 unique (différent du title)
- [ ] Mot-clé dans les 100 premiers mots
- [ ] Au moins 3 liens internes
- [ ] FAQ schema en JSON-LD
- [ ] Image avec alt text contenant le mot-clé
- [ ] URL propre (slug court, sans caractères spéciaux)
- [ ] Mobile-friendly (vérifier le rendu après publication)
```

### Mode 3 — Batch de pages (programmatique)

L'utilisateur donne une liste de combinaisons ville × service.
Produire le contenu pour chaque page en mode batch (chaîne `seo-programmatic-generator`).
Output en format tableau ou CSV copiable dans Sanity.

### Règles spécifiques SEO NeedHelp

1. **Données réelles = avantage concurrentiel** — les concurrents n'ont pas les données de prix et de volume NeedHelp. Chaque page doit exploiter cet avantage
2. **1 page = 1 intent** — ne pas mélanger "plombier Lyon" et "plombier Marseille" sur la même page
3. **Contenu > technique** — le Growth Manager n'a pas accès au backend. Le levier est le contenu, pas les optimisations techniques
4. **Quick wins Search Console d'abord** — optimiser les pages existantes en position 4-20 est plus rapide et plus impactant que créer de nouvelles pages
5. **Pas de contenu thin** — Google pénalise les pages programmatiques de faible qualité. Minimum 500 mots de contenu utile et unique par page
6. **FAQ = featured snippet** — les FAQ bien structurées captent les "Position 0" et les "People Also Ask". Toujours les inclure
7. **Sanity-friendly** — le contenu doit être structuré en blocs copiables dans l'interface Sanity (pas de HTML complexe que le GM ne peut pas gérer)
8. **Vérifier après publication** — toujours vérifier le rendu live + soumettre l'URL dans Search Console pour accélérer l'indexation

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/seo-registry.md` — Vérifier que la page n'existe pas déjà (anti-doublon)
2. `wiki/concepts/seo/seo-needhelp-strategy.md` — Stratégie SEO NeedHelp
3. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Ton et positionnement
4. `raw/integrated/SEO/Suivi-SEO-2026.md` — Queue de production SEO
5. `raw/integrated/Outils/Sanity-CMS-Pages.md` — Structure Sanity (URLs, IDs partenaires)

### Lire SI PERTINENT
- `wiki/entities/partners/` — Infos partenaires B2B2C si page partenaire
- `wiki/entities/tools/sanity.md` — Config Sanity

### Écrire APRÈS production
1. Page → `projects/theo-seo/articles/YYYY-MM-DD_sanity_[slug].md`
2. Registre SEO → ajouter ligne dans `wiki/seo-registry.md`
3. Daily note → `raw/daily/YYYY-MM-DD.md` (cf section "Remontée daily" ci-dessous)

---

## 🔔 Remontée daily Théo — OBLIGATOIRE (cf `projects/theo-seo/AGENTS.md`)

**Après chaque page Sanity buildée**, appender dans `raw/daily/YYYY-MM-DD.md` :

### A. Section `### 🔍 Théo (SEO)` (zone Actionnable)

Pour chaque page produite, ajouter une ligne :
```markdown
- [ ] **Sanity build [slug-page]** — page prête pour push #45 → [lien markdown relatif]
```

Règles :
- Un `- [ ]` par page — **jamais grouper** dans un seul item
- Lien vers le fichier markdown réel (`projects/theo-seo/articles/...`)
- Si aucune page produite → ne rien appender

### B. Zone Live (zone basse `## 🪵 Live & log`)

Ajouter une ligne par run :
```
HH:MM | théo | [résumé run #28 — N pages buildées] → [lien output]
```

### C. Régression connue 2026-05

Le non-respect de cette règle a causé l'incident 07/05 (5 refresh proposals jamais remontées au daily, GT a dû les détecter manuellement). Cette règle est **non-négociable** et doit être appliquée même si le run est partiel ou échoue partiellement.
