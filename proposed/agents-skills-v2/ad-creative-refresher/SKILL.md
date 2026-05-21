---
name: ad-creative-refresher
description: >
  Diagnostique la fatigue créative des annonces Google Ads NeedHelp et génère de nouvelles
  variantes. Extension du skill ads-optimizer existant. Déclencher quand l'utilisateur dit
  "rafraîchis les ads", "creative fatigue", "nouvelles variantes", "refresh créa", "CTR en
  baisse", "les ads fatiguent", "nouvelles accroches", ou fournit des métriques d'annonces
  avec des performances en déclin. Use when the user asks to execute, audit, generate,
  prioritize, or improve work that clearly matches ad creative refresher, especially NeedHelp
  growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not
  trigger for generic definitions, unrelated one-off questions, simple factual lookups, or
  when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `ad-creative-refresher` workflow or asks for a concrete NeedHelp deliverable in the `ad creative refresher` domain.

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

# Ad Creative Refresher — NeedHelp

## ⚠️ RÈGLE CRITIQUE — Délai de conversion 7j (à appliquer AVANT tout diagnostic de fatigue)

NeedHelp a un **délai de conversion ~7 jours**. Toute reco CPA / conversion / ROAS doit respecter la fenêtre temporelle :

| Fenêtre                      | Âge des données | Usage autorisé                                                                                                                                                                     |
| ---------------------------- | --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **S-0** (semaine en cours)   | 0–6j            | ❌ Pas d'analyse CPA/conv. Données non consolidées.                                                                                                                                 |
| **S-1** (semaine précédente) | 7–13j           | ❌ Pas d'analyse CPA/conv. Les conversions continuent d'arriver. Seules les métriques instantanées (CTR, CPC, impressions, Quality Score, Ad Strength, search terms) sont lisibles. |
| **S-2**                      | 14–20j          | ⚠️ Premier seuil exploitable avec précaution.                                                                                                                                      |
| **S-3 et au-delà**           | 21j+            | ✅ Données fiables pour décisions CPA/ROAS.                                                                                                                                         |

**Implication spécifique pour ce skill :**
- **Diagnostic de fatigue basé sur CTR / impressions / fréquence → OK sur S-1 et S-0** (métriques instantanées).
- **Diagnostic de fatigue basé sur CPA/conv qui monte → exclure S-0 et S-1 du calcul**, baseline à partir de S-2.
- Jamais conclure "cette créa est morte" uniquement sur un CPA/conv S-1 dégradé : c'est probablement le délai de conv, pas la créa.
- Règle : un signal de fatigue CPA/conv doit s'appuyer sur **au moins 3 semaines consécutives à partir de S-2** pour être actionnable.

---

## Quand utiliser ce skill

Quand les performances des annonces Google Ads déclinent (CTR en baisse, CPA en hausse) et qu'il faut générer de nouvelles variantes créatives. Se positionne en amont du skill `ads-optimizer` existant.

## Dépendances

Charge `needhelp-brand-context` pour le tone of voice et le vocabulaire.
Peut chaîner vers `ads-optimizer` pour l'optimisation complète des nouvelles annonces.

## Instructions

### Étape 1 — Diagnostic de fatigue

L'utilisateur fournit ses annonces actuelles avec métriques. Formats acceptés :
- Texte brut : titres + descriptions + CTR/CPA
- CSV : export Google Ads avec colonnes (headline, description, impressions, clicks, CTR, conversions, CPA)
- Copier-coller depuis l'interface Google Ads

Analyser et identifier :
- **Éléments fatigués** : titres ou descriptions dont le CTR a baissé de >15% sur 4+ semaines
- **Patterns de decay** : baisse progressive (fatigue naturelle) vs chute brutale (changement de marché/concurrence)
- **Diversité actuelle** : les annonces couvrent-elles assez d'angles différents ou sont-elles toutes similaires ?
- **Score de saturation** : estimation basée sur le ratio impressions/fréquence

Produire un diagnostic en 5-10 lignes max :
```
## 🔍 Diagnostic créatif

**Saturation** : [Faible/Moyenne/Élevée]
**Éléments les plus fatigués** : [liste des titres/descriptions en déclin]
**Angle dominant actuel** : [ex: "tous les titres sont axés prix, aucun sur la rapidité"]
**Opportunité principale** : [ex: "tester l'angle urgence/rapidité"]
```

### Étape 2 — Génération de variantes

Produire des nouvelles variantes organisées en **3 angles distincts** :

**Angle 1 — Urgence / Rapidité**
Focus : intervention rapide, disponibilité immédiate, résolution du problème
Exemples d'accroches : "Plombier disponible aujourd'hui", "Intervention en 2h", "Votre urgence, notre priorité"

**Angle 2 — Confiance / Preuve sociale**
Focus : prestataires vérifiés, avis clients, nombre de missions réalisées
Exemples d'accroches : "4.8/5 de satisfaction", "Pros vérifiés et assurés", "+10 000 missions réalisées"

**Angle 3 — Simplicité / Bénéfice**
Focus : facilité d'utilisation, devis gratuit, pas d'engagement
Exemples d'accroches : "Devis gratuit en 5 min", "Comparez les pros près de chez vous", "Sans engagement"

Pour chaque angle, générer :
- **5 titres RSA** (max 30 caractères chacun)
- **2 descriptions RSA** (max 90 caractères chacune)
- **1 URL path suggestion** (max 15 caractères × 2 segments)

### Format de sortie

```
## 🔄 Nouvelles variantes — [Catégorie/Service]

### Angle 1 : Urgence / Rapidité
**Titres :**
1. [titre] (XX chars)
2. [titre] (XX chars)
3. [titre] (XX chars)
4. [titre] (XX chars)
5. [titre] (XX chars)

**Descriptions :**
1. [description] (XX chars)
2. [description] (XX chars)

**URL path :** /[segment1]/[segment2]

---

### Angle 2 : Confiance / Preuve sociale
[même structure]

---

### Angle 3 : Simplicité / Bénéfice
[même structure]

---

### 📋 Plan de test recommandé
| Priorité | Action | Raison |
|----------|--------|--------|
| 1 | [tester tel titre] | [pourquoi — ex: angle non couvert actuellement] |
| 2 | [tester telle description] | [pourquoi] |
| 3 | [combiner titres angle 1 + desc angle 2] | [pourquoi] |

### ⚠️ Score de diversité
[Évaluation : les nouvelles variantes couvrent-elles des angles que les annonces actuelles ne couvrent pas ? Score /10]
```

### Règles

1. **Toujours en français** — adapté au marché NeedHelp
2. **Respecter les limites de caractères** Google Ads : titres 30 chars, descriptions 90 chars. Vérifier systématiquement et afficher le compte.
3. **Pas de ALL CAPS** sauf la première lettre de chaque titre
4. **Pas de ponctuation excessive** (pas de "!!!", pas de "???")
5. **Intégrer des données réelles** si disponibles : "4.8/5", "+500 pros", "Réponse en 2h" — mais ne JAMAIS inventer de chiffres
6. **Différencier des annonces existantes** — le but est de tester de NOUVEAUX angles, pas de reformuler les mêmes
7. **CTA variés** : alterner entre "Devis gratuit", "Comparez les pros", "Trouvez votre pro", "Demandez un devis"
8. **Adapter par catégorie** : les accroches pour un plombier (urgence) sont différentes de celles pour un peintre (projet planifié) ou un déménageur (organisation)

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Tone of voice, positioning, vocabulaire et données NeedHelp pour adapter les variantes créatives
2. `projects/adele-ads/campaigns/` — Consulter les campagnes en place pour identifier les angles déjà couverts et éviter la duplication
3. `wiki/concepts/ads/google-ads-needhelp-strategy.md` — Stratégie ads NeedHelp pour comprendre les angles prioritaires (urgence vs confiance vs simplicité)
4. `wiki/index.md` — Catalogue wiki pour identifier les insights existants sur les tendances créatives

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger les variantes créatives générées, diagnostic de fatigue réalisé, angles testés, et nombre de variantes productrices par angle
- **Optionnel** : si nouvelles variantes révèlent un pattern de fatigue systématique → documenter dans `wiki/concepts/ads/creative-fatigue-tracking.md`
