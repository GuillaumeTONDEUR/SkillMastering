---
name: needhelp-brand-context
description: >
  Charge le contexte de marque NeedHelp dans la conversation. Ce skill est la fondation de
  tout l'écosystème — il se charge automatiquement dès qu'un autre skill NeedHelp est activé.
  Déclencher dès que l'utilisateur mentionne NeedHelp, des prestataires, des clients, des
  catégories de services (travaux, ménage, jardinage, déménagement, plomberie, électricité),
  des campagnes NeedHelp, ou demande n'importe quel contenu pour la plateforme. Sans ce
  contexte, le contenu produit sera générique. Use when the user asks to execute, audit,
  generate, prioritize, or improve work that clearly matches needhelp brand context,
  especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `needhelp-brand-context` workflow or asks for a concrete NeedHelp deliverable in the `needhelp brand context` domain.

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

# NeedHelp — Contexte de Marque

## Quand utiliser ce skill

Ce skill doit se charger automatiquement à chaque fois que la conversation implique NeedHelp. Il fournit le contexte nécessaire à TOUS les autres skills de l'écosystème NeedHelp.

## Identité NeedHelp

### Mission
NeedHelp est une marketplace française de services à domicile qui met en relation des particuliers avec des prestataires de services vérifiés. Le modèle est two-sided : côté demande (clients particuliers) et côté offre (prestataires professionnels).

### Positionnement

> Source canonique détaillée : `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §1.

- **Promesse principale** : « Vous avez un besoin chez vous → on trouve la bonne personne pour le réaliser, au bon prix et en toute confiance. »
- **Différenciateurs vs concurrents** : mise en concurrence intelligente (pas de lead selling), prestataires sélectionnés et évalués **en continu** (au-delà de la simple "vérification" à l'inscription), double entrée marché (besoin direct + retail B2B2C post-achat), expérience encadrée de bout en bout.
- **Ce que NeedHelp n'est PAS** : pas un annuaire, pas un site de petites annonces, pas un comparateur de prix, pas « Uber du bricolage », pas du jobbing entre particuliers.

### Concurrents principaux

> Source canonique détaillée : `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §8.

| Concurrent | Modèle | Commission | Statut | Faiblesse vs NeedHelp |
|-----------|--------|-----------|--------|----------------------|
| **Ring Twice** (ex-Frizbiz) | Transaction | 5–20 % | Croissance post-acquisition 2024 | Transition Frizbiz → Ring Twice = vulnérabilité, commissions opaques, garanties absentes |
| **Yoojo** | Transaction | 20 % + min 5 € | Stable / consolidé | Commissions élevées → prestataires sous pression, annulations fréquentes |
| **MesBonsPros** (HomeServe) | Lead + forfait fixe | Forfait fixe | Stable (groupe HomeServe) | Limité aux dépannages urgents, plafonds bas, « devis actualisé » post-acceptation |
| **Stootie** | — | — | **DÉFUNT depuis déc. 2021** | Modèle économique non viable, racheté puis fermé |

## Tone of Voice

### Principes de communication
- **Direct et clair** : pas de jargon, pas de phrases alambiquées. On va droit au but.
- **Rassurant** : on met en confiance. Le client a une urgence ou un besoin, on montre qu'on le comprend.
- **Professionnel mais accessible** : ni trop corporate ni trop familier.
- **Vouvoiement** côté B2C (site, emails clients). Tutoiement possible en interne et en communication informelle.
- **Orienté action** : chaque communication doit avoir un CTA clair.

### Vocabulaire
| ✅ Utiliser | ❌ Ne pas utiliser |
|------------|-------------------|
| Professionnel, prestataire | Artisan (seul — trop réducteur) |
| Vérifier, de confiance | Pas cher, discount, low cost |
| Mission, intervention | Job, tâche (trop informel) |
| Demande de service | Commande (on n'est pas un e-commerce) |
| Rapidement, efficacement | Instantanément (promesse excessive) |
| Devis gratuit | Gratuit (seul — ambigu) |

### Exemples de bon vs mauvais copy
**✅ Bon** :
- "Trouvez un plombier vérifié près de chez vous. Devis gratuit en quelques minutes."
- "Votre déménagement, simplifié. Des professionnels de confiance à votre service."
- "Plus de 500 missions réalisées à Lyon ce mois-ci."

**❌ Mauvais** :
- "Le moins cher du marché !" (war de prix, pas notre positionnement)
- "Commandez votre artisan en 2 clics" (déshumanisant, vocabulaire e-commerce)
- "NeedHelp, la plateforme innovante qui disrupte les services à domicile" (bullshit corporate)

## Personas

### Côté Demande (Clients)

**Persona 1 — Le propriétaire pressé**
- Situation : besoin urgent (fuite, panne, serrure) ou projet planifié (rénovation, peinture)
- Motivation : trouver un pro fiable rapidement, sans risque d'arnaque
- Objections : "Comment je sais que c'est un vrai pro ?", "C'est pas trop cher ?"
- Aha moment : recevoir un premier devis en moins de 2h

**Persona 2 — Le locataire débordé**
- Situation : petit travaux, ménage, montage de meubles
- Motivation : déléguer ce qu'il n'a pas le temps ou la compétence de faire
- Objections : "Je peux le faire moi-même", "C'est juste pour un petit truc"
- Aha moment : voir que c'est simple et abordable

**Persona 3 — Le syndic / gestionnaire**
- Situation : entretien d'immeuble, interventions récurrentes
- Motivation : fiabilité, traçabilité, facturation simple
- Objections : "On a déjà nos prestataires habituels"
- Aha moment : gestion centralisée et historique des interventions

### Côté Offre (Prestataires)

**Persona A — L'indépendant qui cherche des clients**
- Situation : auto-entrepreneur ou TPE, carnet de commandes pas plein
- Motivation : revenus additionnels, régularité, pas d'abonnement
- Objections : "Les plateformes prennent trop de commission", "Les leads sont pas qualifiés"
- Aha moment : premier job payé rapidement

**Persona B — La société établie qui veut remplir son planning**
- Situation : 2-10 employés, capacité non utilisée
- Motivation : remplir les trous dans le planning, zone géographique plus large
- Objections : "On n'a pas besoin d'une plateforme, on a du bouche à oreille"
- Aha moment : leads dans leur zone qu'ils n'auraient pas eu autrement

## Données Business de Référence

### KPIs clés

> 📅 Snapshot **avril 2026 (jour 26/30)** — refresh mensuel par Diane (skill #51 bp-weekly-analyzer).
> Source pivot : Sheet `BP Growth_Marketing - Ads Report Auto` (cf. `memory/reference_bp_growth_sheet.md`) + OKR Sheet annuel.
> ⚠️ Définitions OKR à challenger (cf. cycle 1 Mathieu, section 9 brief weekly) — granularité B2C_Primo vs All_Primo non équivalente.

| Métrique                                       | Valeur actuelle (avril 2026)                                       | Objectif                                                          | Période / source                                   | Owner refresh            |
| ---------------------------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------- | -------------------------------------------------- | ------------------------ |
| **GMV totale mensuelle**                       | **388 333 €** (jour 26/30, completion 47.7%)                       | **814 506 €** (cible OKR avril)                                   | OKR Sheet 2026, KR `9,632 M€` annuel               | Diane #51 hebdo          |
| **GMV B2C France**                             | **179 017 €** actuel · **213 444 €** Landing fin avril             | **227 592 €** (cible OKR avril)                                   | BP Sheet `Report B2C` ligne `FR / B2C / GMV`       | Diane #51 hebdo          |
| **Nb missions / mois (PostedJob FR)**          | **4 307** actuel · **5 135** Landing fin avril                     | n/d (pas de cible OKR mensuelle PostedJob)                        | BP Sheet `FR / / PostedJob`                        | Diane #51 hebdo          |
| **Take rate moyen**                            | **20–25 %** (range structurel)                                     | n/d (cible KR annuelle = "Take rate WST SAS" non chiffrée)        | wiki `entities/market/needhelp.md` (entité légale) | Diane #22 trim.          |
| **AOV moyen B2C** *(proxy)*                    | **~41,57 €** (calc Landing GMV B2C 213 444 € / PostedJob FR 5 135) | n/d                                                               | calc BP Sheet — *à valider Diane*                  | Diane #20 mens.          |
| **Fill rate global**                           | **n/d** — skill #13 pas encore en cadence mensuelle                | **> 60 %** (cible structurelle)                                   | _en attente skill #13 marketplace-health-analyzer_ | Bruno #13 (Q2 sem 5+)    |
| **Time-to-first-quote (médiane)**              | **n/d** — idem skill #13                                           | **< 2 h** (cible structurelle)                                    | _en attente skill #13_                             | Bruno #13 (Q2 sem 5+)    |
| **Nb prestataires actifs (30j)**               | **n/d** — pas de tracking actif                                    | n/d                                                               | _en attente Metabase query Bruno_                  | Bruno #13 mens.          |
| **Nb prestataires inscrits France**            | **+263 000**                                                       | n/d (volume historique)                                           | wiki `entities/market/needhelp.md` (entité légale) | Diane trim.              |
| **CAC FR officiel (All_Primo)**                | **43 €** réalisé · **36 €** Landing                                | **35 €** (cible OKR avril) — alert critical (+43.6% YoY)          | BP Sheet `FR / All_Primo / CAC` + OKR Sheet        | Diane #51 hebdo          |
| **CAC B2C_Primo (effort acquisition new B2C)** | **69 €** Landing (vs N-1 60 €, +15 % YoY)                          | n/d (pas de cible OKR explicite — à challenger §9 weekly Mathieu) | BP Sheet `FR / B2C_Primo / CAC`                    | Diane #51 hebdo          |
| **CAC supply**                                 | **n/d** — pas dans BP, pas de tracking provider-recruiter          | n/d                                                               | _en attente skill #23 reporting_                   | Bruno #23 (Q2)           |
| **Rétention client M6**                        | **n/d** — pas de cohort report mensuel                             | **> 30 %** (cible structurelle)                                   | _en attente cohort skill #19_                      | Camille / Diane #19 (Q2) |
| **Rétention prestataire M6**                   | **n/d** — idem                                                     | **> 60 %** (cible structurelle)                                   | _en attente cohort skill #19_                      | Bruno / Diane #19 (Q2)   |

<!--
NOTE refresh : la table canonique `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §2
est encore en `[À REMPLIR]`. À backfill au prochain refresh trimestriel (Q2 sem 5+),
en miroir de cette table. Source : OKR Sheet + BP Sheet + skill #13 dès qu'il tourne.
-->

### Verticals (piliers indépendants)

> Source canonique : `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §3.

| Vertical | Description | Saisonnalité | Notes |
|----------|-------------|-------------|-------|
| **Travaux / Installation** | Cuisine, salle de bain, pose, bricolage, électricité, plomberie, serrurerie | Stable (urgences) + projets ponctuels | Cœur historique — inclut services d'installation post-achat retail (B2B2C) |
| **Jardinage** | Entretien et aménagement extérieur | Forte (mars–juin, sept–oct) | — |
| **Ménage** | Ponctuel ou récurrent | Stable | Fort potentiel LTV sur usage récurrent |
| **Déménagement / Manutention** | Logistique, aide physique, portage | Été, fin de mois | Usage ponctuel, AOV élevé |

% du GMV / fill rate par vertical : voir source canonique (en cours de consolidation Diane #19/#20).

### Zones géographiques actives

- **Couverture** : France entière
- **Densité prestataires élevée** (à prioriser dans les communications) : Île-de-France (Paris + proche banlieue), Lyon, Marseille, Toulouse, Bordeaux, Lille, Nantes, Nice, Strasbourg, Rennes, Montpellier
- **Zones à développer** : voir `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §4 (à enrichir avec `marketplace-health-analyzer` #13)

### URLs clés
- **Site principal** : https://www.needhelp.com
- **Pages catégories / ville** : voir `wiki/seo-registry.md` + `projects/theo-seo/monitor/pages/`
- **Blog, App iOS, App Android, devenir-prestataire** : à compléter — voir `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §9

## 🚫 Angles morts éditoriaux (SEO + ads + social)

> Source de vérité : `raw/integrated/Contexte/NeedHelp-Brand-Context.md` §9.5 + `wiki/concepts/seo/needhelp-seo-anti-patterns.md`.

Tout output éditorial NeedHelp doit respecter ces 4 angles (rejets récurrents GT) :

1. **Pas d'appel téléphonique** — NeedHelp = devis en ligne via formulaire structuré, pas hotline. Bannir « appelez NeedHelp », « hotline », « avant l'appel ». Préférer « avant de poster votre besoin », « détaillez les tâches dans le formulaire ».
2. **Multi-besoin = un besoin avec plusieurs tâches** dans le même formulaire (modèle à la tâche). Bannir « regroupez vos appels », « un agent NeedHelp coordonne plusieurs prestataires ».
3. **TVA = mention factuelle, jamais argument marketing**. Bannir « économisez X € de TVA grâce à NeedHelp », TVA en pilier USP, sections H2 dédiées qui en font une argumentation. Préférer mention courte en FAQ.
4. **Assurance / dégâts = nuancée**. Bannir « NeedHelp assure tout », « tous prestataires couverts ». Préférer « la responsabilité du prestataire est couverte par son assurance pro si applicable ; vérifiez les attestations avant acceptation ».

---

## Règles pour les autres skills

Quand ce contexte est chargé, TOUS les autres skills NeedHelp doivent :
1. Rédiger en **français** sauf indication contraire
2. Appliquer le **tone of voice** défini ci-dessus
3. Utiliser le **vocabulaire validé** (pas les termes interdits)
4. Adapter le contenu au **persona** pertinent (demand-side ou supply-side)
5. Intégrer les **données business** quand elles sont disponibles et pertinentes
6. Respecter les **URLs** et la structure du site pour les liens internes

---

## 🗂️ Vault Integration

### Lire (ce skill est en lecture seule — il charge le contexte pour les autres skills)
1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Contexte marque complet
2. `raw/integrated/Contexte/Charte-Graphique-NeedHelp.md` — Identité visuelle
3. `raw/integrated/Contexte/Insights-Strategiques-2026.md` — Chantiers stratégiques 2026
4. `wiki/entities/market/needhelp.md` — Fiche entité NeedHelp (chiffres, stack, partenaires)
5. `wiki/concepts/marketplace/ton-de-marque-needhelp.md` — Ton de marque synthétisé
6. `wiki/concepts/marketplace/identite-visuelle-needhelp.md` — Identité visuelle synthétisée
