---
name: landing-page-copywriter
description: >
  Génère le copy complet d'une landing page NeedHelp optimisée conversion. Déclencher quand
  l'utilisateur dit "écris la landing page", "copy de page", "page de service", "page de
  destination", "LP pour [service]", "page d'atterrissage", "copy conversion", ou demande du
  contenu pour une page web orientée acquisition/conversion. Use when the user asks to
  execute, audit, generate, prioritize, or improve work that clearly matches landing page
  copywriter, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `landing-page-copywriter` workflow or asks for a concrete NeedHelp deliverable in the `landing page copywriter` domain.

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

# Landing Page Copywriter — NeedHelp

## Quand utiliser ce skill

Pour créer le copy d'une landing page NeedHelp (Google Ads, SEO, ou campagne) optimisée pour la conversion.

## Dépendances

Charge `needhelp-brand-context` pour le tone of voice et les données.

## Instructions

### Input requis

- **Service** : catégorie (plomberie, ménage, déménagement...)
- **Ville** (optionnel) : pour la localisation
- **Persona cible** : propriétaire pressé, locataire, syndic...
- **Source de trafic** : Google Ads (intent élevé), SEO (intent moyen), Social (intent faible)
- **Données NeedHelp** (optionnel) : nb de pros, note moyenne, nb de missions, prix moyen

### Structure de la landing page

```
## 🖥️ Landing Page — [Service] [Ville]
**Source** : [Google Ads / SEO / Social]
**Persona** : [persona cible]

---

### HERO SECTION
**Headline** : [Max 10 mots — bénéfice principal clair]
**Sous-titre** : [1 phrase — clarifier le comment + rassurer]
**CTA principal** : [Texte du bouton — orienté action]
**Élément de preuve** : [ex: "⭐ 4.8/5 — X avis clients" ou "X professionnels vérifiés"]

Variante B headline : [alternative à A/B tester]

---

### BLOC "COMMENT ÇA MARCHE" (3 étapes)
1. **[Verbe d'action]** — [1 phrase explicative]
2. **[Verbe d'action]** — [1 phrase explicative]
3. **[Verbe d'action]** — [1 phrase explicative]

---

### BLOC USP (3 arguments)
**USP 1 — [Titre court]**
[2 phrases : bénéfice + preuve]

**USP 2 — [Titre court]**
[2 phrases : bénéfice + preuve]

**USP 3 — [Titre court]**
[2 phrases : bénéfice + preuve]

---

### BLOC SOCIAL PROOF
**Témoignage 1** : "[Verbatim court]" — [Prénom], [Ville]
**Témoignage 2** : "[Verbatim court]" — [Prénom], [Ville]
**Chiffre clé** : [ex: "+10 000 missions réalisées" ou "98% de clients satisfaits"]

---

### BLOC FAQ (3-4 questions)
**Q : [Question basée sur les objections du persona]**
R : [Réponse rassurante, 2-3 phrases]

---

### CTA FINAL
**Headline de clôture** : [Reformuler le bénéfice avec urgence douce]
**CTA** : [Même bouton que le hero — cohérence]
**Ligne de réassurance** : [ex: "Gratuit, sans engagement, réponse en 2h en moyenne"]
```

### Adaptation par source de trafic

| Source | Ton | Longueur | Focus |
|--------|-----|----------|-------|
| Google Ads (high intent) | Direct, orienté action | Court — aller vite au CTA | Répondre au besoin immédiat |
| SEO (medium intent) | Informatif + persuasif | Moyen — éduquer puis convertir | Expliquer + rassurer |
| Social (low intent) | Engageant, storytelling | Plus long — créer le besoin | Problème → Solution → Preuve |

### Framework de copywriting

Utiliser le framework **PAS** (Problem — Agitate — Solve) adapté aux services :
- **Problem** : "Votre [problème] vous empêche de [désir]"
- **Agitate** : "Chercher un pro fiable prend du temps, les arnaques existent, les devis sont opaques"
- **Solve** : "NeedHelp vous connecte avec des professionnels vérifiés en quelques minutes"

### Règles

1. **Mobile-first** : phrases courtes, paragraphes de 2 lignes max, CTA visible sans scroller
2. **Un seul objectif par page** : poster une demande. Pas de liens sortants, pas de distractions
3. **Données réelles** : intégrer les chiffres NeedHelp si fournis. Ne JAMAIS inventer
4. **Objections du persona** : la FAQ doit répondre aux vraies objections, pas à des questions génériques
5. **Urgence douce** : pas de countdown timers ou de fausse rareté. L'urgence vient du besoin du client ("Votre fuite n'attend pas")
6. **Preuve sociale concrète** : des chiffres et des témoignages, pas des affirmations vagues

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Tone of voice, USPs, données de confiance (nb pros, note moyenne, nb missions) pour intégrer les chiffres réels
2. `wiki/synthesis/needhelp-seo-audit-2026.md` — Insights sur les pages existantes et les objections clés des personas par service
3. `wiki/concepts/growth/chantiers-strategiques-2026.md` — Priorités marketing NeedHelp pour aligner le copy aux objectifs de conversion
4. `projects/adele-ads/landing-pages/` — Consulter les LPs existantes pour éviter la duplication et comprendre les patterns performants

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le service × ville de la LP, source de trafic (GA/SEO/Social), personas cibles, et structure copy utilisée (PAS/autre)
- **Optionnel** : si copy révèle une objection nouvelle → ajouter dans `wiki/synthesis/needhelp-objections-personas.md`
