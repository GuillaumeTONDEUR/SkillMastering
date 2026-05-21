---
name: social-copy-generator
description: >
  Transforme un brief de slot issu de social-content-planner en copy social complet prêt à
  publier (IG caption + hooks Reel, FB post, TikTok script + captions, Pinterest
  title/description). Extension spécialisée et automatisée de social-media-content-engine,
  branchée sur le catalogue services v3.1 (slugs UTM), la tone-of-voice NeedHelp et le
  format-playbook. Déclencher quand l'utilisateur dit "génère le copy", "écris les posts du
  calendrier", "rédige les captions", "transforme le plan en posts", "génère les textes... Use
  when the user asks to execute, audit, generate, prioritize, or improve work that clearly
  matches social copy generator, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `social-copy-generator` workflow or asks for a concrete NeedHelp deliverable in the `social copy generator` domain.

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

# social-copy-generator — Générateur de copy multi-réseau

## 🎯 Objectif

Transformer un **brief de slot** (issu de `social-content-planner`) en **copy publiable**, réseau par réseau, avec les spécificités format/ton/longueur de chaque plateforme.

Skill **exécutant** (production), à la suite du skill **orchestrateur** (`social-content-planner`). C'est le moteur qui remplit les slots validés du calendrier.

Conçu comme **extension** (pas remplacement) de `social-media-content-engine` (skill 27) : plus ciblé, plus automatique, nourri par le calendrier + catalogue v3.1.

---

## 🗂️ Vault Integration

### À lire au démarrage

| Fichier | Usage |
|---------|-------|
| `wiki/social/services-catalog.md` | Slugs autoritatifs + argument "Assurance NeedHelp" (flag X dans le catalogue) si applicable |
| `wiki/social/tone-of-voice.md` | Règles des 4 tons (Service direct / Premium inspiration / Humour galère / Conseil expert) |
| `wiki/social/format-playbook.md` | Spécifications par réseau × format (longueur caption, nb hashtags, hooks…) |
| `wiki/social/hashtag-strategy.md` | Banques de hashtags par vertical + règle 70/20/10 (top/moyen/long tail) |
| `wiki/social/personas.md` | Tons et vocabulaire selon audience ciblée |
| `raw/integrated/Contexte/NeedHelp-Brand-Context.md` | Contexte marque NeedHelp |
| Input direct : le plan calendrier produit par `social-content-planner` | Briefs de slots à remplir |

### À écrire en sortie

- **Fichier copy** : `projects/lola-social/posts/copy/YYYY-MM-DD_copy-SX-a-SY.md` (même naming que le calendrier parent)
- **Mise à jour daily note** : `raw/daily/YYYY-MM-DD.md`

---

## 📥 Inputs attendus

Soit un **fichier calendrier** (chemin), soit un **brief de slot** individuel passé directement :

```
Slot : IG · Reel · 18h30 · Conseils
Sous-thème : ménage-printemps-checklist
Slug : home-cleaning (utm_source=303)
Ton : Conseil expert
Brief : Checklist 5 étapes avant l'invitation du printemps — angle réassurance pro qualifié
```

---

## 🧱 Méthode de rédaction

### Étape 1 — Analyse du brief

1. Identifier réseau, format, pilier, ton, slug, sous-thème.
2. Charger les règles format correspondantes (cf. `format-playbook.md`).
3. Charger les règles ton (cf. `tone-of-voice.md`).

### Étape 2 — Rédaction par réseau

#### Instagram Reel
- **Hook** : 3 variantes de hooks (1re seconde — accroche visuelle + verbale)
- **Script** : 15–30s, découpé en scènes avec timecodes
- **Caption** : 125 caractères visibles avant "plus" → accroche + CTA court. Puis développement 3-5 lignes. Finir par CTA explicite vers URL.
- **Hashtags** : 8-12 (règle 70/20/10)
- **CTA** : "Lien en bio" ou URL courte (si testé en bio)

#### Instagram Carrousel
- **Slide 1** : titre accroche (max 10 mots)
- **Slides 2-5 (ou 2-9)** : 1 message clé par slide (max 20 mots)
- **Slide finale** : CTA + rappel marque
- **Caption** : comme Reel, adaptée pour lecture après scroll

#### Instagram Story
- **Texte intégré** : max 80 caractères
- **Stickers CTA** : sondage / quiz / lien swipe-up si vertical ≥10k

#### Facebook Post
- **Accroche** : 1 ligne (avant le "Voir plus")
- **Corps** : 3-5 paragraphes courts, ton plus posé qu'IG
- **Hashtags** : 2-3 max (FB sature vite)
- **Lien** : URL complète avec UTM (FB aime les liens natifs)

#### TikTok Vidéo
- **Hook** : 2 variantes (première seconde — pattern interrupt)
- **Script** : 20-45s, écrit comme on parle, beats courts
- **Caption** : 150 caractères max, tease sans spoiler
- **Hashtags** : 4-6 (2 macro #NeedHelp + 2-3 vertical + 1 trend du moment si pertinent)
- **Son** : suggérer son tendance si applicable (depuis `trends-log.md`)

#### Pinterest Pin
- **Titre** : 40-60 car, optimisé recherche (SEO Pinterest)
- **Description** : 200-300 car, keyword-rich, naturelle
- **URL** : avec UTM `utm_source=318`
- **Hashtags** : 3-5 intégrés à la description

### Étape 3 — UTM & CTA

Pour **chaque** copy qui mentionne un lien :
- Toujours utiliser le format `https://www.needhelp.com/posting/{slug}/start?utm_source={ID}&utm_medium=social`
- IDs : FB/IG = 303 · Pinterest = 318 · TikTok = 354
- **Ne jamais omettre les UTM** — c'est la seule trace de retour perf pour le scanner.

### Étape 4 — Anti-hallucination

Avant de livrer :
- ✅ Slug utilisé = présent dans `services-catalog.md` v3.1 ? (liste de 109 slugs actifs)
- ✅ Claim chiffré présent ? → doit être sourcé ou retiré
- ✅ Nom de prestataire / localisation spécifique ? → retiré sauf si fourni dans le brief
- ✅ Promesse de résultat garanti ? → reformulée (jamais "votre ménage impeccable garanti", plutôt "prestataire qualifié")
- ✅ Flag "Assurance NeedHelp" mentionné si le slug porte le flag X dans le catalogue ? (argument différenciant)

---

## 📤 Output — structure livrable

Pour un calendrier complet, un fichier par semaine groupant tous les posts. Pour un slot unique, bloc autonome.

```markdown
# ✍️ Copy social — Semaine X · YYYY-MM-DD à YYYY-MM-DD

> Généré le YYYY-MM-DD par social-copy-generator
> Source : projects/lola-social/posts/calendars/YYYY-MM-DD_plan-SX-a-SY.md

---

## 🎬 Lundi DD · IG Reel · 18h30

**Pilier** : Conseils · **Sous-thème** : ménage-printemps-checklist · **Ton** : Conseil expert
**Slug** : home-cleaning · **UTM** : utm_source=303&utm_medium=social

### Hook (3 variantes à tester)
1. "5 trucs à faire AVANT de recevoir ce printemps (le dernier va te surprendre)"
2. "Ton intérieur après l'hiver ? Voilà les 5 gestes qui changent tout"
3. "Je ne savais pas qu'il fallait faire CA avant le printemps…"

### Script (25s · 5 scènes)
[0–3s] [plan 1 + incrustation texte hook]
[3–8s] [scène 2 — geste n°1]
…

### Caption publiable
🌸 Le vrai réveil de ta maison, c'est maintenant.

Voilà les 5 étapes qu'un pro du ménage fait toujours en 1er au printemps :
1. …
2. …

👉 Besoin d'un coup de main qualifié ? Lien en bio (profil vérifié + assurance NeedHelp incluse)

#MenageDePrintemps #NettoyageDeFond #NeedHelp ...

### CTA
👉 https://www.needhelp.com/posting/home-cleaning/start?utm_source=303&utm_medium=social

---

## 📘 Lundi DD · FB Carrousel · 19h00
…
```

---

## 🔗 Chaînage

| En amont | En aval |
|----------|---------|
| `social-content-planner` (produit le plan + briefs de slots) | `social-visual-briefer` (Sprint 3 — briefs visuels à partir de ce copy) |
| `social-trends-scout` (peut suggérer sons TikTok à intégrer) | `social-scheduler-exporter` (Sprint 4) |

---

## ⚠️ Règles dures

1. **Jamais inventer un slug** — uniquement `services-catalog.md` v3.1.
2. **Jamais omettre les UTM** — chaque lien doit porter `utm_source` + `utm_medium=social`.
3. **Jamais reformuler une tournure contraire au ton NeedHelp** (cf. `tone-of-voice.md` — pas de chichi premium sur l'humour galère, pas d'emoji spam sur le conseil expert).
4. **Respecter la longueur réseau** — un Reel caption qui fait 2000 char = FAIL.
5. **Toujours produire le copy en français.**
6. **Jamais écrire dans `published-log.md`** — c'est `social-performance-scanner` qui le fait post-publication.

---

*v1.0 — 2026-04-15 — création Sprint 2 (pipeline social media machine).*
