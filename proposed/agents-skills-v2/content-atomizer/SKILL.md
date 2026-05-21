---
name: content-atomizer
description: >
  Prend un contenu long (article, newsletter, rapport) et le découpe en 10-15 assets
  multi-canaux dans le tone of voice NeedHelp. Déclencher quand l'utilisateur dit "atomise ce
  contenu", "repurpose", "décline en posts", "social media content", "transforme en posts",
  "contenu réseaux sociaux", "adapte pour LinkedIn/Instagram/X". Use when the user asks to
  execute, audit, generate, prioritize, or improve work that clearly matches content atomizer,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `content-atomizer` workflow or asks for a concrete NeedHelp deliverable in the `content atomizer` domain.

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

# Content Atomizer — NeedHelp

## Quand utiliser ce skill

Pour maximiser la valeur d'un contenu **long** (article, newsletter, rapport) en le déclinant sur tous les canaux. Input = un contenu source autonome.

> **Différence avec `#41 social-copy-generator`** : si tu pars d'un **slot de calendrier** (issu de `#49 social-content-planner`) avec brief + slug catalogue + UTMs requis → utiliser `#41`. Ce skill (`#15`) part d'un long contenu sans brief, et produit des assets multi-canaux génériques (LinkedIn, X, Instagram, Email snippets).

## Dépendances

Charge `needhelp-brand-context` pour le tone of voice.

## Instructions

### Input

Un contenu source : article de blog, newsletter, rapport, étude, communiqué. Texte ou URL.

### Output

```
## ✂️ Atomisation — "[Titre du contenu source]"

### LinkedIn (3 posts)

**Post 1 — Hook + insight principal**
[Hook d'1 ligne qui arrête le scroll]

[Développement en 5-8 lignes — 1 insight clé du contenu]

[CTA soft : question ouverte ou lien]

---

**Post 2 — Data/stat highlight**
[Chiffre marquant du contenu comme hook]

[Contexte + implication en 4-6 lignes]

[CTA : "Qu'en pensez-vous ?"]

---

**Post 3 — Liste/tips extraits**
[Hook : "X conseils pour [sujet]"]

[Liste en 3-5 points — format scannable]

[CTA vers l'article complet]

---

### X / Twitter (5 posts)

**Tweet 1** : [Hook + stat — max 280 chars] + lien
**Tweet 2** : [Citation / punchline du contenu — max 280 chars]
**Tweet 3** : [Question ouverte liée au sujet — engagement]
**Tweet 4** : [Conseil actionnable en 1 phrase]
**Tweet 5** : [Thread opener si le sujet s'y prête — "🧵 [X] choses que j'ai apprises sur [sujet]"]

---

### Instagram (2 formats)

**Carrousel (5-7 slides)**
- Slide 1 : [Titre accrocheur — le hook]
- Slide 2-5 : [1 point clé par slide — phrase courte + visuel suggéré]
- Slide 6 : [Récap / chiffre clé]
- Slide 7 : [CTA + branding NeedHelp]

**Story (2-3 frames)**
- Frame 1 : [Question/stat — sondage ou quiz]
- Frame 2 : [Réponse / insight]
- Frame 3 : [Swipe up / lien vers article]

---

### Email / Newsletter (2 snippets)

**Snippet court** (pour intégrer dans une newsletter existante) :
[3-4 lignes + CTA "Lire l'article complet"]

**Snippet long** (pour un bloc dédié) :
[6-8 lignes avec contexte + insight principal + CTA]

---

### Calendrier de publication suggéré
| Jour | Canal | Asset | Objectif |
|------|-------|-------|----------|
| J+0 | LinkedIn | Post 1 | Lancement |
| J+0 | X | Tweet 1 | Amplification |
| J+1 | Instagram | Story | Engagement |
| J+2 | LinkedIn | Post 2 | Relance |
| J+3 | X | Tweet 3 | Discussion |
| J+5 | Instagram | Carrousel | Contenu riche |
| J+7 | LinkedIn | Post 3 | Queue longue |
| J+7 | Newsletter | Snippet | Base email |
```

### Règles

1. **Chaque asset est autonome** — doit fonctionner sans avoir lu l'article source
2. **Adapter le format au canal** — LinkedIn = paragraphes, X = percutant et court, Instagram = visuel
3. **Pas de copier-coller** — reformuler, pas extraire des phrases entières
4. **Hook first** — la première ligne de chaque asset détermine si on lit la suite
5. **Tone NeedHelp** — professionnel, pas de jargon marketing, orienté bénéfice client/prestataire
6. **Pas tout le même jour** — étaler sur 7-10 jours pour maximiser la portée

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Contexte marque, tone of voice, personas pour adapter les assets
2. `wiki/index.md` — Catalogue wiki pour identifier les pages pertinentes

### Écrire après avoir produit un output

- **Output folder** `projects/lola-social/posts/` — Chaque atomisation (LinkedIn posts, tweets, Instagram, stories, email snippets) dans : `YYYYMMDD_content-atomization_[titre-source].md`
- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger contenu source, nombre d'assets, canaux, insights de ton/format
