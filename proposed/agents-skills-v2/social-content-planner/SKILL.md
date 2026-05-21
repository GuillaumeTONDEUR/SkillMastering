---
name: social-content-planner
description: >
  Orchestrateur du calendrier social NeedHelp (IG + FB + TikTok + Pinterest). Construit un
  plan éditorial 1 à 4 semaines × N réseaux à partir des piliers éditoriaux, du catalogue
  services, du calendrier saisonnier, du journal de tendances et du log des posts publiés
  (anti-doublon 30j rolling). Propose pour chaque slot : pilier + sous-thème + service lié +
  slug + ton + format + brief court. Déclencher quand l'utilisateur dit "planifie le social",
  "calendrier RS", "plan éditorial IG/FB/TikTok", "que publier cette... Use when the user asks
  to execute, audit, generate, prioritize, or improve work that clearly matches social content
  planner, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `social-content-planner` workflow or asks for a concrete NeedHelp deliverable in the `social content planner` domain.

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

# social-content-planner — Orchestrateur calendrier social NeedHelp

## 🎯 Objectif

Construire un calendrier éditorial **multi-réseaux** (IG, FB, TikTok, Pinterest) sur 1 à 4 semaines, avec pour chaque slot une proposition structurée + option B alternative, ancrée sur :

1. **Les 5 piliers éditoriaux V1** (cf. `wiki/social/editorial-pillars.md`)
2. **Le catalogue services v3.1** (cf. `wiki/social/services-catalog.md`) — slugs autoritatifs + volumes B2C réels
3. **Le calendrier saisonnier** (`wiki/social/services-calendar.md`) — fournie par `social-seasonality-radar`
4. **Le journal de tendances** (`wiki/social/trends-log.md`) — signaux `active`/`cooling` fournis par `social-trends-scout`
5. **🆕 Le calendrier unifié Lola × Camille** (`projects/pierre-strategy/unified-publishing-calendar.md`) — chantier 4 brief GT 2026-04-27. Source de vérité maîtresse : aligne Vertical principal + ton commun semaine.
6. **🆕 Le log newsletters Camille** (`wiki/social/published-newsletters-log.md`) — anti-doublon 7j rolling. Empêche un Reel/post avec même angle qu'une newsletter envoyée le même jour.
7. **🆕 Performance insights** (`wiki/social/performance-insights.md`, mis à jour par `projects/lola-social/analytics/compute-insights.py`) — orienter format/heure selon ce qui marche réellement (best_hour FB/IG, format_winner par plateforme).
5. **Le log des posts publiés** (`wiki/social/published-log.md`) — pour **éviter tout doublon sous-thème dans les 30 derniers jours** (règle rolling)
6. **Les insights perf validés** (`wiki/social/performance-insights.md`) — pour réinjecter ce qui marche

Le planner **n'écrit pas le copy final** — il produit un **brief par slot** que `social-copy-generator` transformera en post complet.

---

## 🗂️ Vault Integration

### À lire au démarrage

| Fichier | Usage |
|---------|-------|
| `wiki/social/editorial-pillars.md` | 5 piliers V1 + pondérations (Conseils 35% / FAQ 20% / Transformations 20% / Saisonnier 15% / Coulisses 10%) |
| `wiki/social/services-catalog.md` | 83 slugs back-office + 26 slugs B2C-only → mapping vertical → slug |
| `wiki/social/services-calendar.md` | Saisonnalité verticaux × mois (marronniers FR) |
| `wiki/social/tone-of-voice.md` | 4 tons orthogonaux (Service direct / Premium inspiration / Humour galère / Conseil expert) |
| `wiki/social/format-playbook.md` | Formats par réseau (Reel/Carousel/Story IG, Reel/Carousel/Texte FB, Vidéo TikTok, Pin/Idea Pin Pinterest) |
| `wiki/social/cadence-rules.md` | Règle 2 = anti-doublon 30j rolling |
| `wiki/social/trends-log.md` | Signaux `active` + `cooling` seulement |
| `wiki/social/published-log.md` | **Tous** les posts publiés — filtrer 30 derniers jours pour exclure les sous-thèmes |
| `wiki/social/performance-insights.md` | Insights `active` → à appliquer |

### À écrire en sortie

- **Fichier calendrier** : `projects/lola-social/posts/calendars/YYYY-MM-DD_plan-SX-a-SY.md` (X et Y = n° ISO des semaines couvertes)
- **Mise à jour daily note** : `raw/daily/YYYY-MM-DD.md` → ajouter ligne "Plan social Sx→Sy généré → [lien]"
- **NE PAS écrire dans** `published-log.md` (lecture seule — c'est le scanner post-publication qui y écrit)

---

## 📥 Inputs attendus

Au minimum :
- **Période** : "semaine prochaine", "3 prochaines semaines", "semaine du 27 avril", "mai entier"…
- **Réseaux** : par défaut IG + FB + TikTok. Pinterest optionnel (demander si inclure).

Optionnel :
- **Objectif dominant** : acquisition nouvelle demande / notoriété / réactivation dormants / lancement nouveau service
- **Contraintes** : "ne pas parler de Ménage cette semaine", "focus printemps", "pas de TikTok cette semaine"
- **Volume** : par défaut suivre la cadence V1 (cf. `cadence-rules.md`) — IG 3/sem, FB 3/sem, TikTok 3/sem, Pinterest 5/sem

---

## 🧱 Méthode de construction

### Étape 1 — Contexte

1. Résoudre la période → liste de dates × réseaux × créneaux optimaux (issus de `performance-insights` si dispo, sinon défauts format-playbook).
2. Charger les 5 inputs vault (piliers, catalogue, saisonnier, tendances, published-log 30j).
3. Construire la **liste des sous-thèmes exclus** = sous-thèmes présents dans `published-log.md` avec date pub > J-30.

### Étape 2 — Allocation piliers

Pour chaque réseau × chaque semaine :
- Répartir les slots selon les pondérations V1 (35/20/20/15/10).
- Exemple IG 3 posts/sem × 4 semaines = 12 slots → 4 Conseils, 3 FAQ ou Transformations, 2 Saisonnier, 1 Coulisses (arrondis pragmatiques).
- Vérifier que **chaque pilier apparaît au moins 1× par semaine** sur au moins un réseau.

### Étape 3 — Sélection sous-thèmes × services

Pour chaque slot :
1. Proposer 2–3 sous-thèmes candidats compatibles pilier + saison + tendances actives.
2. Filtrer ceux présents dans les exclus anti-doublon 30j.
3. Parmi ceux restants, choisir le sous-thème avec le meilleur **fit score** = (volume B2C slug × fit pilier × alignement tendance active).
4. Récupérer le slug prestation correspondant depuis `services-catalog.md`.
5. Construire URL UTM : `https://www.needhelp.com/posting/{slug}/start?utm_source={ID}&utm_medium=social` avec IDs : 303 (FB/IG), 318 (Pinterest), 354 (TikTok).

### Étape 4 — Ton & Format

- Choisir 1 ton parmi les 4 en fonction du pilier (ex : Transformations → Premium inspiration, FAQ → Conseil expert, Coulisses → Humour galère ou Service direct).
- Choisir le format adapté au réseau (cf. `format-playbook.md`).
- **Varier les tons** : éviter 2 posts consécutifs même ton même réseau.

### Étape 5 — Option B

Pour chaque slot produit, générer une **option B alternative** (autre sous-thème/ton) — permet à GT de switcher rapidement à la validation sans rerun le planner.

---

## 📤 Output — format livrable

Markdown structuré :

```markdown
# 📅 Plan social NeedHelp — Semaines X à Y

> Généré le YYYY-MM-DD par social-content-planner
> Période : lun YYYY-MM-DD → dim YYYY-MM-DD
> Réseaux : IG · FB · TikTok (· Pinterest)
> Total slots : N posts

## 🧭 Synthèse répartition piliers (réel vs cible)

| Pilier | Cible V1 | Plan |
|--------|----------|------|
| Conseils | 35% | xx% |
| FAQ | 20% | xx% |
| Transformations | 20% | xx% |
| Saisonnier | 15% | xx% |
| Coulisses | 10% | xx% |

## 📌 Signaux de tendances intégrés

- [trend actif #1 du trends-log] → utilisé slot(s) : …
- [trend actif #2] → …

## 🚫 Sous-thèmes exclus (anti-doublon 30j)

- ménage-printemps-checklist (pub 2026-03-22 sur IG)
- …

---

## 📆 Semaine X — du LLL DD au LLL DD

### 🗓️ Lundi DD

**IG · 18h30 · Reel · Pilier Conseils**
- **Sous-thème** : sous-thème-normalise-ici
- **Service** : Vertical → slug-prestation
- **URL CTA** : https://www.needhelp.com/posting/{slug}/start?utm_source=303&utm_medium=social
- **Ton** : Conseil expert
- **Brief** : [3-4 phrases — angle, accroche, structure, CTA final]
- **Option B** : [alt sous-thème + ton] · brief court

**FB · 19h00 · Carrousel · Pilier FAQ**
- …

**TikTok · 20h00 · Vidéo 30s · Pilier Coulisses**
- …

### 🗓️ Mercredi DD
…

---

## ✅ Validation humaine

Pour chaque slot : ✅ OK / 🔄 option B / ✏️ à ajuster / ❌ skip
```

---

## 🔗 Chaînage avec les autres skills

| En amont | En aval |
|----------|---------|
| `social-trends-scout` (produit `trends-log.md`) | `social-copy-generator` (lit ce plan → écrit le copy final) |
| `social-seasonality-radar` (produit `services-calendar.md`) | `social-visual-briefer` (Sprint 3 — produit briefs visuels) |
| `social-performance-scanner` (produit `performance-insights.md`) | `social-scheduler-exporter` (Sprint 4 — export planable) |

---

## ⚠️ Règles dures

1. **Jamais de doublon sous-thème dans les 30 derniers jours par réseau** — si aucune option libre → élargir aux piliers connexes + signaler `⚠️ saturation sous-thèmes vertical X`.
2. **Jamais inventer un slug prestation** — uniquement ceux de `services-catalog.md` v3.1.
3. **Toujours construire l'URL UTM** au bon format avec le bon ID réseau.
4. **Respecter le contexte marque** — charger `needhelp-brand-context` si incertain sur ton/positionnement.
5. **Slot vide accepté** : si aucune proposition ne passe les filtres qualité → noter `🛑 slot à laisser vide` plutôt que forcer du contenu faible.

---

## 🧪 Livrable démo Sprint 2

Calendrier **3 semaines × 3 réseaux** (IG + FB + TikTok) = ~27 slots avec option B pour chacun. Livré en 1 fichier Markdown dans `projects/lola-social/posts/calendars/`.

---

*v1.0 — 2026-04-15 — création Sprint 2 (pipeline social media machine).*
