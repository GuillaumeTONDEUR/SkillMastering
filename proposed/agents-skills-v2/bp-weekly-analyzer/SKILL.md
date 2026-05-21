---
name: bp-weekly-analyzer
description: >
  Analyse l'export CSV du Business Plan Growth Marketing NeedHelp (Google Sheet "BP
  Growth_Marketing - Ads Report Auto"). Parse automatiquement les colonnes Landing (BI) et
  Actuel (BJ) du mois en cours, compare vs même mois N-1, vs mois précédent (MoM), et cumul Q
  vs Q N-1. Produit un diagnostic complet avec alertes, tableau par canal, et 3-5 actions
  prioritaires. Sauvegarde le rapport en Markdown dans le vault + crée une page Notion Suivi
  Semaine. Déclencher systématiquement quand l'utilisateur uploade un CSV du... Use when the
  user asks to execute, audit, generate, prioritize, or improve work that clearly matches bp
  weekly analyzer, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social,
  Sanity, or orchestration workflows. Do not trigger for generic definitions, unrelated
  one-off questions, simple factual lookups, or when another more specific NeedHelp skill owns
  the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `bp-weekly-analyzer` workflow or asks for a concrete NeedHelp deliverable in the `bp weekly analyzer` domain.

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

# BP Weekly Analyzer — Analyse du Business Plan Growth

Ce skill est le rituel du lundi matin : tu reçois le CSV export du BP Growth Marketing, tu le parses, tu produis un diagnostic complet et des actions concrètes. Le Growth Manager ne veut pas passer 1h à décortiquer un tableur — il veut savoir en 2 minutes où ça va, où ça craque, et quoi faire cette semaine.

## Ce que le CSV contient

Le fichier "BP Growth_Marketing - Ads Report Auto - Report - B2C .csv" est un export du Google Sheet avec :

- **Ligne 1-3** : En-têtes multi-niveaux (années, mois, labels)
- **Colonne A** : Géo (FR, All, ALL)
- **Colonne B** : Segment — c'est la clé de lecture principale. Valeurs courantes :
  - `B2C`, `B2C_Primo`, `All_Primo`, `All` — métriques globales
  - `Google Ads - B2C` — canal principal (~80% budget)
  - `SEO- B2C`, `CRM- B2C` — canaux gratuits
  - `AdminTag -B2C`, `AdminTag All_Primo` — canal retail B2B2C
  - `Bing Ads - B2C`, `FacebookAds`, `Affiliation` — canaux secondaires/tests
  - `BricoDépot- Quotation`, `Castorama - Quotation`, `IKEA` — partenaires
  - `Budget`, `FR` — lignes budget/spend
- **Colonne C** : Métrique (Sessions, GMV, CA HT, PostedJob, New clients, CVR0, ROAS HT, CAC, CPJ, Spent, CA Net HT, CA/session…)
- **Colonnes historiques** : Données mensuelles depuis 2022, colonnes annuelles agrégées
- **Colonne LANDING (BI)** : Estimation fin de mois en cours — c'est LA colonne de référence pour juger le mois
- **Colonne Actuel (BJ)** : Données réelles accumulées à date (en cours de mois)
- **Colonnes de droite** : Comparaisons Q1 YoY (Q1 N-1, Q1 actuel, Delta) et Mars YoY

Le CSV utilise des **narrow no-break spaces (U+202F)** comme séparateurs de milliers — le script de parsing gère ce cas. Les montants peuvent avoir un suffixe `€`, les pourcentages un suffixe `%`, et les erreurs de calcul s'affichent `#DIV/0!`.

## Dépendances

- **Script** : `scripts/parse_bp_csv.py` (inclus dans ce skill) — parse le CSV et produit du JSON ou du Markdown
- **MCP Notion** : `mcp__15a880cf-e345-4764-9508-4f14eb334470__notion-create-pages`
- **Database Notion** : `25a27761-8fef-806b-b81d-f69a19aa1d05` (Suivi Semaine NeedHelp)

## Instructions

### Étape 1 — Parser le CSV

Exécuter le script de parsing sur le fichier CSV uploadé :

```bash
python3 <chemin-skill>/scripts/parse_bp_csv.py "<chemin-csv>" --output json
```

Cela produit un JSON avec pour chaque métrique :
- `landing` / `actuel` : valeurs du mois en cours (Landing = projection fin de mois, Actuel = données à date)
- `n1` : même mois l'an dernier (la comparaison YoY principale)
- `prev_month` : mois précédent (pour le MoM)
- `yoy_pct` / `mom_pct` : variations calculées automatiquement
- `completion_pct` : % de réalisation (actuel / landing)
- `alert` : `critical` / `warning` / `null` — détecté automatiquement
- `q1_n1` / `q1_current` / `q_delta_raw` : comparaisons trimestrielles

Vérifier que `current_month`, `same_month_n1` et `prev_month` sont correctement détectés dans le JSON. Si le script retourne 0 metrics, le format du CSV a peut-être changé — parser manuellement en s'appuyant sur la structure décrite ci-dessus.

### Étape 2 — Produire l'analyse structurée

Construire l'analyse en **7 blocs**. L'ordre est important — commencer par le verdict, puis ce qui brûle, puis le détail.

---

**BLOC 1 — Résumé exécutif (3 lignes max)**

Le verdict du mois en une phrase : le mois est en avance, en retard, ou dans les clous ? Le ROAS tient-il ? Quel est le fait saillant numéro 1 ?

Puis deux métriques-clés en une ligne chacune :
- Sessions + GMV Landing vs N-1 (le volume)
- ROAS + CAC (la rentabilité)

Exemple :
> **Avril démute en recul structurel.** Sessions Landing 287K (-23% vs avr-25), GMV 185K€ (-25%). Le ROAS B2C tombe à 0,99 — sous la barre de rentabilité pour la première fois.

---

**BLOC 2 — Alertes 🚨 (5-8 max, regroupées par thème)**

Ne pas lister toutes les alertes du JSON brut. Regrouper par thème et ne garder que les plus impactantes en €.

Thèmes possibles :
- **Rentabilité** : ROAS < 1, ROAS en chute YoY > 30%
- **Volumes** : Sessions/GMV/CA en chute > 20% YoY
- **Coûts** : Budget ou CAC en hausse > 30% YoY sans retour
- **Canaux en danger** : canal avec ROAS < 0.5 ou CA qui s'effondre

Format :
```
🔴 [Métrique] [Canal] : [valeur Landing] ([YoY%]) — [impact en € ou conséquence]
🟠 [Métrique] [Canal] : [valeur] ([YoY%])
```

Seuils :
- 🔴 ROAS < 1 (on perd de l'argent sur chaque euro investi)
- 🔴 Volume YoY < -20% (chute structurelle, pas saisonnière)
- 🔴 Coût YoY > +30% (explosion sans retour proportionnel)
- 🟠 Volume YoY entre -10% et -20%
- 🟠 Coût YoY entre +15% et +30%

---

**BLOC 3 — Core FR B2C (tableau complet)**

Tableau avec TOUTES les métriques core FR. C'est la vue de synthèse principale, il ne faut rien oublier.

Colonnes obligatoires : Segment | Métrique | **Landing** | **N-1** | **YoY** | **MoM** | **Réalisé**

Lignes obligatoires (dans cet ordre) :
1. FR All — Sessions
2. FR B2C — GMV
3. FR B2C — CA HT
4. FR B2C — PostedJob
5. FR B2C_Primo — New clients
6. FR All_Primo — New clients
7. FR All — CVR0
8. FR B2C — ROAS HT
9. FR B2C_Primo — CAC
10. FR B2C — CPJ
11. FR — Adwords (spend)

Ajouter un flag visuel : 🔴 si alerte critique, 🟠 si warning, 🟢 si YoY > +15% (bonne nouvelle).

---

**BLOC 4 — Performance par canal (6 sous-sections)**

Chaque sous-section : 2-4 lignes avec les chiffres clés + un verdict d'une phrase.

**4.1 Google Ads B2C** (moteur principal, ~80% budget)
- Sessions, PostedJob, New Client, CA Net HT, Spent, ROAS, CPJ, CAC
- Verdict : Le ROAS est-il > 1 ? Le budget est-il en ligne ? Le volume justifie-t-il le spend ?

**4.2 SEO B2C** (trafic gratuit, indicateur de santé long terme)
- Sessions, PostedJob, CA Net HT
- Attention spéciale : si Sessions baissent moins que CA, c'est un problème de monétisation (conversion ou panier moyen), pas de trafic. Le signaler explicitement.

**4.3 CRM B2C** (base installée, indicateur de rétention/activation)
- Sessions, PostedJob, CA Net HT
- Si sessions CRM chutent, c'est un signal de désengagement de la base — recommander un audit des séquences email.

**4.4 AdminTag / Retail** (canal B2B2C via partenaires)
- GMV Brut, CA HT, CA Primo HT, % GMV B2C, NewClient, ROAS
- Ce canal est stratégique : il pèse de plus en plus dans le mix. Signaler l'évolution du % GMV B2C.

**4.5 Canaux secondaires** (Bing, Facebook, Affiliation)
- Pour chaque : Sessions, PostedJob, CA, Spent, ROAS
- Signal d'alerte immédiat si ROAS < 0.5 et budget significatif (> 1 000€). Recommander couper ou réallouer.
- Pour les canaux nouveaux (pas de N-1) : comparer au mois précédent et donner un verdict "à poursuivre / à couper / trop tôt pour juger".

**4.6 Partenaires Retail** (Brico Dépôt, Castorama, IKEA)
- Sessions, New clients
- Si un partenaire passe à 0 sessions (ex: IKEA), le signaler clairement.

---

**BLOC 5 — Q1 YoY (tendances de fond)**

Utiliser les colonnes Q1 du CSV (pas recalculer). Si les colonnes Q1 ne sont pas disponibles, skip ce bloc.

Présenter en tableau : Métrique | Q1 N-1 | Q1 Actuel | Delta

Insight obligatoire : le Q1 confirme-t-il ou contredit-il la tendance du mois en cours ? Par exemple : "Q1 en croissance mais avril en chute = retournement de tendance possible" vs "Q1 et avril alignés = tendance de fond".

---

**BLOC 6 — Actions prioritaires de la semaine (3-5 actions)**

C'est le bloc le plus important pour le Growth Manager. Chaque action DOIT être :
1. **Numérotée de 1 à 5** (pas de numérotation fantaisiste)
2. **Avec un verbe d'action** en premier (Couper, Réduire, Investiguer, Relancer, Réallouer, Auditer…)
3. **Avec le chiffre qui justifie** (€ gaspillés, % de chute, ROAS actuel…)
4. **Faisable cette semaine** — pas de "repenser la stratégie globale"

Ordre = impact € décroissant. L'action qui sauve ou récupère le plus d'argent en premier.

Exemples de bonnes actions :
```
1. Couper Bing Ads — ROAS 0,21 pour 6 458€ de landing. Réallouer vers Google Ads.
2. Auditer la monétisation SEO — CA -47% YoY mais sessions seulement -13%. Problème de conversion, pas de trafic.
3. Relancer les séquences CRM Braze — sessions CRM -37%, l'activation de la base décroche.
4. Challenger le budget Google Ads — +27% de spend pour un ROAS à 0,90. Optimiser avant d'injecter plus.
5. Amplifier AdminTag — seul canal en croissance CA (+14%). Identifier les leviers de scale.
```

Exemples de mauvaises actions (ne pas faire) :
```
❌ "Améliorer la stratégie SEO" → trop vague, pas actionnable cette semaine
❌ "Surveiller le ROAS" → surveiller n'est pas une action
❌ "Action 3. Investiguer..." → numérotation qui ne commence pas à 1
```

---

**BLOC 7 — Points de vigilance (semaine prochaine)**

3-4 points max. Ce qui n'est pas urgent cette semaine mais à surveiller :
- Tendances qui pourraient s'aggraver
- Canaux nouveaux à réévaluer avec plus de données
- Saisonnalité attendue
- Paradoxes à élucider (ex: volume en hausse mais CA en baisse)

---

### Étape 3 — Sauvegarder dans le vault

Sauvegarder le rapport Markdown :
```
projects/adele-ads/dashboards/YYYY-MM-DD_bp-weekly-analysis.md
```

Mettre à jour la daily note `raw/daily/YYYY-MM-DD.md` avec un résumé de 3 lignes :
```
## BP Weekly Analysis
- [Verdict 1 ligne]
- 🔴 X alertes critiques | 🟠 X warnings | ✅ X actions
- Rapport complet : [[projects/adele-ads/dashboards/YYYY-MM-DD_bp-weekly-analysis]]
```

### Étape 4 — Créer la page Notion

Utiliser `mcp__15a880cf-e345-4764-9508-4f14eb334470__notion-create-pages` **directement, sans demander confirmation** :

**Propriétés**
```
Parent database : 25a27761-8fef-806b-b81d-f69a19aa1d05
Name            : "📊 BP Analysis — [Mois YYYY]"
Select (Type)   : "Adwords"
Status          : "Not started"
Date            : date d'aujourd'hui
```

**Contenu de la page** — reprendre les 7 blocs en adaptant le formatage Notion :

```
## Résumé exécutif
[Verdict en 3 lignes — reprendre le Bloc 1]

---

## 🚨 Alertes
[Reprendre Bloc 2 — alertes regroupées par thème]

---

## 📊 Core FR B2C
[Reprendre Bloc 3 — tableau complet Landing vs N-1 vs MoM]

---

## 📡 Performance par canal

### Google Ads B2C
[Bloc 4.1 — chiffres clés + verdict]

### SEO B2C
[Bloc 4.2]

### CRM B2C
[Bloc 4.3]

### AdminTag / Retail
[Bloc 4.4]

### Canaux secondaires
[Bloc 4.5]

### Partenaires
[Bloc 4.6]

---

## 📈 Q1 YoY
[Bloc 5 — si disponible]

---

## ✅ Actions de la semaine
☐ [Action 1 — verbe + canal + chiffre]
☐ [Action 2]
☐ [Action 3]
☐ [Action 4]
☐ [Action 5]

---

## 👀 À surveiller
[Bloc 7]
```

### Étape 5 — Confirmer

Afficher un récapitulatif concis dans la conversation :
```
✅ Analyse BP [Mois YYYY] terminée

📄 Rapport : projects/adele-ads/dashboards/YYYY-MM-DD_bp-weekly-analysis.md
📋 Notion : [lien de la page créée]

[Verdict 1 ligne]
🔴 X alertes critiques | 🟠 X warnings
✅ X actions cette semaine :
  1. [Action 1 résumée]
  2. [Action 2 résumée]
  3. [...]
```

## Règles

1. **Toujours utiliser le script de parsing** — ne pas parser le CSV à la main. Le script gère les narrow no-break spaces (U+202F) et détecte automatiquement les colonnes Landing/Actuel.
2. **Landing = la projection fin de mois** — c'est la base de TOUTES les comparaisons (YoY, MoM). Pas la colonne "Actuel" qui est le partiel.
3. **Actions numérotées 1 à N, impact € d'abord** — chaque action a un verbe, un canal, un chiffre. Pas de numérotation qui saute.
4. **Max 5 actions** — au-delà c'est irréaliste pour la semaine. Le reste va dans "À surveiller".
5. **Max 8 alertes** — 20 alertes rouges = 0 alertes. Prioriser par impact € réel.
6. **Créer Notion sans demander** — le lundi matin, on veut la page, pas une question de confirmation.
7. **MoM ≠ alerte en soi** — une baisse avril vs mars peut être saisonnière. Toujours croiser avec le YoY avant de s'alarmer. Le YoY est le juge de paix.
8. **Tableau Core complet** — le Bloc 3 doit avoir les 11 lignes listées, sans exception. C'est la vue de synthèse que le Growth Manager scan en premier.
9. **Distinguer volume vs efficacité** — quand les sessions baissent mais le CVR0 monte, le signaler. Quand le CA baisse plus que les sessions, c'est un problème de monétisation, pas de trafic.

## 🗂️ Vault Integration

**Lire au démarrage :**
- `raw/integrated/Contexte/NeedHelp-Brand-Context.md` (contexte marque pour les recommandations)
- Dernier rapport BP s'il existe dans `projects/adele-ads/dashboards/` (pour comparer l'évolution semaine sur semaine)

**Écrire :**
- `projects/adele-ads/dashboards/YYYY-MM-DD_bp-weekly-analysis.md`
- Mettre à jour `raw/daily/YYYY-MM-DD.md`
