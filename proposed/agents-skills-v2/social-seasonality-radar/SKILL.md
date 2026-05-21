---
name: social-seasonality-radar
description: >
  Radar saisonnier NeedHelp — lit le calendrier des services
  (wiki/social/services-calendar.md) + le marronnier FR (jours fériés, saisons, fêtes
  commerciales, événements récurrents) et produit une liste priorisée de fenêtres saisonnières
  à activer côté social, mappées aux verticaux et piliers. Alimente le social-content-planner
  pour la part "Saisonnier" (15% du mix V1). Déclencher quand l'utilisateur dit "saisonnalité
  social", "quoi publier à [saison/mois]", "marronniers FR", "plan saisonnier", "pic
  activité... Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches social seasonality radar, especially NeedHelp growth, SEO, Ads, CRM,
  data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `social-seasonality-radar` workflow or asks for a concrete NeedHelp deliverable in the `social seasonality radar` domain.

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

# social-seasonality-radar — Radar saisonnier social NeedHelp

## 🎯 Objectif

Fournir au `social-content-planner` une **liste priorisée de fenêtres saisonnières activables** dans les 1 à 3 prochains mois, mappées :
- au **vertical NeedHelp** qui pic (Travaux, Ménage, Jardin, Montage, Déménagement, Électricité+Plomberie)
- aux **piliers éditoriaux** (Saisonnier direct + FAQ/Conseils en accompagnement)
- aux **dates clés FR** (fériés, changement de saison, rentrée, soldes, fêtes commerciales, événements récurrents type salon, déclencheurs météo…)

Skill **lecture + synthèse** (pas d'écriture vault hormis le rapport de sortie).

---

## 🗂️ Vault Integration

### À lire au démarrage

| Fichier | Usage |
|---------|-------|
| `wiki/social/services-calendar.md` | Saisonnalité verticaux × mois (si existant, sinon à construire) |
| `wiki/social/services-catalog.md` | Slugs + volumes B2C par vertical — pour pondérer les pics |
| Marronnier FR interne (voir §Base marronnier ci-dessous) | Dates clés calendrier français |

### À écrire en sortie

- **Rapport de radar** : `projects/lola-social/posts/seasonality/YYYY-MM-DD_radar-[periode].md`
- **Mise à jour daily note** : `raw/daily/YYYY-MM-DD.md`
- **NE PAS écrire dans** `services-calendar.md` directement (peut proposer des mises à jour → GT valide)

---

## 📥 Inputs attendus

- **Période** : "mai 2026", "3 prochains mois", "semaine du 4 mai"…
- **Optionnel** : focus vertical ("seulement Jardin"), ou focus pilier ("ignore le Saisonnier fête, je veux le Saisonnier météo").

---

## 🧱 Méthode

### Étape 1 — Base marronnier FR

Liste socle des fenêtres récurrentes à activer (à compléter au fil du temps) :

| Fenêtre | Période | Verticaux fit | Angles éditoriaux |
|---------|---------|---------------|-------------------|
| Printemps / grand ménage | mi-mars → mi-mai | Ménage · Jardin | Transformations, Conseils, FAQ "par où commencer" |
| Vacances de Pâques | fin avril | Jardin · Ménage | Coulisses ("comment nos pros gèrent la pause") · Saisonnier |
| Fête des mères | dim fin mai | Ménage · Montage | Offrir un coup de main, kit déco |
| Fête des pères | 3e dim juin | Bricolage · Montage | Kit outillage, montage atelier père |
| Avant vacances été | mi-juin → mi-juillet | Ménage état des lieux · Jardin · Plomberie | "Check-list avant départ" |
| Rentrée | fin août → mi-sept | Montage · Déménagement · Travaux | "Réinstaller sa rentrée", "Rentrée sereine" |
| Soldes automne / Black Friday | novembre | Décoration · Montage · Électricité | "Les équipements à faire installer pendant les soldes" |
| Avant Noël | décembre S-50 | Ménage "avant invités" · Montage déco · Électricité guirlandes | Transformations rapides |
| Entre-deux fêtes | 26-31 déc | Ménage post-repas · Jardinage hiver | Coulisses, humour galère |
| Nouvel an / bonnes résolutions | S1-S3 janvier | Rangement · Ménage · Travaux | "Le projet que tu repousses depuis X" |
| Saint Valentin | 14 février | Décoration · Ménage | Léger, humour |
| Changement d'heure | mars / octobre | Électricité · Déco | Astuces, ambiance |
| Météo trigger pluie forte | aléatoire | Plomberie · Toiture · Ménage | Urgence, FAQ "dégât des eaux" |
| Météo trigger canicule | aléatoire | Clim · Jardin · Ménage | FAQ, Conseils |
| Météo trigger vague froid | aléatoire | Chauffage · Plomberie · Électricité | FAQ, urgence |
| État des lieux | permanent (fin de mois, 1er mois) | Ménage fin de bail · Peinture · Travaux | FAQ, Transformations |

Cette table est un **socle évolutif** — à enrichir dans `services-calendar.md` au fil des apprentissages.

### Étape 2 — Scoring des fenêtres

Pour chaque fenêtre tombant dans la période demandée :
- **Poids saisonnalité** (base marronnier) : fort / moyen / faible
- **Volume vertical** (catalogue services v3.1) : volumes B2C slug sur le même mois N-1 si dispo
- **Absence de doublon planning** : si la fenêtre a déjà été couverte intensément sur la même période l'année dernière, alterner l'angle.

### Étape 3 — Recommandations slots

Pour chaque fenêtre prioritaire, proposer :
- **Nombre de posts recommandés** sur la fenêtre (tous réseaux confondus)
- **Répartition par pilier** (typiquement 50% Saisonnier + 30% Conseils + 20% FAQ)
- **Verticaux à activer**
- **3-5 angles éditoriaux** exploitables (sous-thèmes candidats, pas doublonnés du published-log.md 30j)

---

## 📤 Output — rapport radar

```markdown
# 🌦️ Radar saisonnier social — Période [LLL YYYY → LLL YYYY]

> Généré le YYYY-MM-DD par social-seasonality-radar
> Horizon : N semaines · N fenêtres identifiées

## 🎯 Top 3 fenêtres prioritaires

### 1. [Nom fenêtre] — [dates]
- **Verticaux** : Jardin + Ménage (volumes B2C : 1 200 pub mois N-1)
- **Poids saisonnier** : fort
- **Répartition recommandée** : 6 posts Saisonnier + 3 Conseils + 2 FAQ sur la fenêtre
- **Angles éditoriaux** (5 sous-thèmes candidats) :
  1. …
  2. …
- **Format dominant suggéré** : Reel IG + Vidéo TikTok + Pin Pinterest
- **À coordonner avec** : campagne Braze printemps, landing page `/jardinage`

### 2. …
### 3. …

## 📅 Toutes les fenêtres de la période

| Date / Période | Fenêtre | Verticaux | Poids | N posts reco | Réseaux prio |
|----------------|---------|-----------|-------|--------------|--------------|
| … | … | … | … | … | … |

## 🚨 Alertes météo/événementielles à surveiller
- Canicule probable juin : basculer angles clim/ventilation/rideaux.
- …

## 💡 Recommandations au planner
- Prévoir le **Saisonnier 15%** du mix sur les fenêtres 1 et 2 en priorité.
- Réserver 1 slot / semaine pour un angle météo réactif.
- Signaler à GT si la fenêtre chevauche un pic Ads (anti-cannibalisation).
```

---

## 🔗 Chaînage

| En amont | En aval |
|----------|---------|
| Catalogue services (pour volumes) | `social-content-planner` (consomme ce rapport) |
| Ads seasonal campaign planner (skill 17 — `seasonal-campaign-planner`) pour alignement | `social-trends-scout` (veille des trends qui peuvent amplifier une fenêtre saisonnière) |

---

## ⚠️ Règles dures

1. **Toujours caler sur le catalogue services v3.1** — pas de fenêtre sans vertical mappable.
2. **Ne pas toucher à `services-calendar.md`** — proposer des enrichissements à GT, il valide manuellement.
3. **Fenêtre météo = soft trigger** — signaler comme "à activer si prévision confirmée", pas comme slot figé.
4. **Coordination Ads** : si la fenêtre est déjà surfinançée côté Ads, signaler l'anti-cannibalisation potentielle.
5. **Horizon max recommandé** : 3 mois — au-delà, trop peu fiable.

---

*v1.0 — 2026-04-15 — création Sprint 2 (pipeline social media machine).*
