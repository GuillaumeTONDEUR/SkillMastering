---
type: skill-learnings-index
skill: 00-sophie
pattern_version: 1.0
pattern_origin: Vague 3+ plan vault audit `ok-en-gros-je-elegant-hopcroft.md` (POC 2026-04-28)
maintained_by: GT (manuel) + skill-smith hebdo dim 18h + insights-miner mensuel (1er du mois 9h)
last_updated: 2026-04-28
description: |
  Append-only log of lessons learned from Sophie skill executions.
  Chaque entrée = 1 leçon extraite d'une exécution concrète, avec date / context / rule / source / status.
  À enrichir manuellement par GT au fil des corrections, et automatiquement par insights-miner mensuel
  qui détecte les patterns récurrents (≥3 mentions du même type) dans wiki/log.md + daily notes + submissions.

format_entry: |
  Chaque entrée :
  - **Date** : YYYY-MM-DD
  - **Context** : situation concrète (skill run, capacité X, output)
  - **Rule** : règle extraite à appliquer aux runs futurs
  - **Source** : fichier de provenance (lessons-learned, feedback memory, submission, wiki)
  - **Status** : 🆕 (nouveau) / ✅ (validé runs suivants) / ⚠️ (à confirmer) / 🔁 (récurrent N×)
  - **Patch applied** : OUI/NON — si patché dans SKILL.md ou template, mentionner où
---

# Sophie — Learnings Index

> **Append-only log** des leçons extraites des exécutions Sophie. Nouvelles entrées en haut (par date décroissante).
> **Pattern POC** : si validé après cycle 2 Mathieu (4/05) + retour insights-miner 1er juin → réplication sur tous les skills critiques (Jean, Pierre, Adèle, etc.).

---

## 2026-04-27 — Cycle 1 Weekly Mathieu (capacité 11) — 10 leçons

> **Source primaire** : [`needhelp-skills/orchestrators/sophie-input/weekly-mathieu/_lessons-learned-cycle-1.md`](../../orchestrators/sophie-input/weekly-mathieu/_lessons-learned-cycle-1.md) ⚠️ path à corriger en `orchestrators/sophie-input/weekly-mathieu/` (refonte v3.8 incomplète).
> **Cycle** : 1 (premier run réel), 4 itérations (auto v1 → auto v2 → auto v3 → OdJ final édité GT).

### 🔴 L1 — Landing vs N-1, jamais "actuel" vs N-1

- **Date** : 2026-04-27
- **Context** : capacité 11 cycle 1, tableaux comparatifs sections 1-3 du brief
- **Rule** : toutes les comparaisons mois en cours **doivent utiliser le `landing` BP** (projection fin mois). L'"actuel" sert uniquement d'indicateur d'avancement (% completion), jamais de métrique de comparaison vs N-1 ou MoM.
- **Source** : `_lessons-learned-cycle-1.md` ligne 25-32
- **Status** : 🆕 — patch 2026-04-27, à valider cycle 2
- **Patch applied** : ✅ template `weekly-mathieu/_template.md` + memory `project_weekly_mathieu_lundi_12h.md`

### 🔴 L2 — Section 9 OKR / variables à revoir (NOUVELLE OBLIGATOIRE)

- **Date** : 2026-04-27
- **Context** : capacité 11 cycle 1, manque structurel — cible OKR CAC 35€ All_Primo masquait CAC B2C_Primo 69€ (2× la cible)
- **Rule** : toujours passer en revue les KPIs OKR vs réalité granulaire et flagger les définitions douteuses. Section 9 dédiée obligatoire entre 8 (Organisation) et Conclusion.
- **Source** : `_lessons-learned-cycle-1.md` ligne 36-45
- **Status** : 🆕 — patch 2026-04-27, à valider cycle 2
- **Patch applied** : ✅ template + Sophie SKILL.md capacité 11

### 🔴 L3 — IKEA-style suspect tracking : flag info, pas alerte critique

- **Date** : 2026-04-27
- **Context** : IKEA présenté comme alerte critique (1 737 → 0 sessions YoY) au cycle 1 v1+v2
- **Rule** : quand un partenaire passe de N sessions à 0 sans explication métier → traiter comme **suspect tracking** par défaut (mention info, pas alerte/décision). Probable bug GA4/GTM avant alarme business.
- **Source** : `_lessons-learned-cycle-1.md` ligne 49-52
- **Status** : 🆕 — patch 2026-04-27, à valider cycle 2
- **Patch applied** : ✅ template

### 🔴 L4 — Bing : mention factuelle uniquement, jamais alerte/décision

- **Date** : 2026-04-27
- **Context** : Bing présent dans alertes critiques + décisions à prendre au cycle 1 v1+v2 (kill/lift/réalloc)
- **Rule** : Bing en mention basique dans la section Leviers (volume, ROS factuels), **jamais en alerte critique ni en décision** sauf changement structurel majeur.
- **Source** : `_lessons-learned-cycle-1.md` ligne 56-60 + `memory/feedback_mathieu_communication_neutre.md`
- **Status** : ✅ confirmé (cf annotation GT 23/04 inviolable "Bing marche un peu")
- **Patch applied** : ✅ template + capacité 11 + memory

### 🔴 L5 — Partenaires : sujets actionnables, pas transitions contact

- **Date** : 2026-04-27
- **Context** : SeLoger présenté comme "Go/No Go relance contact (Tristan → Eve Reichmuth)" au cycle 1
- **Rule** : ne pas mettre les transitions de contact partenaire en sujet à discuter. Privilégier les sujets actionnables (design, créa, pilote, produit).
- **Source** : `_lessons-learned-cycle-1.md` ligne 62-66
- **Status** : 🆕 — patch 2026-04-27
- **Patch applied** : ✅ template

### 🔴 L6 — Section Ads structurée tri-état + travaux concrets

- **Date** : 2026-04-27
- **Context** : section Ads brief cycle 1 trop courte sur recos Digimood
- **Rule** : structure obligatoire **En place ✅ / En cours 🔄 / En attente ⏳** + lister chantiers concrets de la semaine + arbitrages explicites en fin.
- **Source** : `_lessons-learned-cycle-1.md` ligne 70-73
- **Status** : 🆕 — patch 2026-04-27
- **Patch applied** : ✅ template

### 🟡 L7 — OdJ : densifier inline (chiffres/dates dans chaque ligne)

- **Date** : 2026-04-27
- **Context** : OdJ cycle 1 avec sections-titres et renvoi au brief — Mathieu doit ouvrir 2 docs
- **Rule** : OdJ avec chiffres/dates inline dans chaque section (Mathieu peut préparer la réunion sans aller au brief).
- **Source** : `_lessons-learned-cycle-1.md` ligne 76-80
- **Status** : 🆕
- **Patch applied** : ✅ template OdJ

### 🟡 L8 — OdJ : durée 30 min default (pas 45-60)

- **Date** : 2026-04-27
- **Context** : 7 sections sur 45-60 min cycle 1 v1+v2 → trop long
- **Rule** : 5 sections sur 30 min, time-box plus serré. Default duration = 30 min.
- **Source** : `_lessons-learned-cycle-1.md` ligne 82-87
- **Status** : 🆕
- **Patch applied** : ✅ template

### 🟡 L9 — Pre-flight : valider ordres de grandeur (montants/volumes)

- **Date** : 2026-04-27
- **Context** : auto v3 a indiqué 45 nouvelles landings (réel 5), 250€/j budget compétiteur (réel 25€/j) — facteur 10 d'erreur
- **Rule** : valider les chiffres concrets (montants, volumes) auprès du brief Adèle ou re-confirmer avec GT. Ne pas approximer en ordre de grandeur.
- **Source** : `_lessons-learned-cycle-1.md` ligne 107-111
- **Status** : 🔴 critique — leçon générique applicable à TOUS les skills Sophie qui produisent des chiffres
- **Patch applied** : ✅ pre-flight check capacité 11 + à étendre aux autres capacités

### 🟡 L10 — Filtre neutralité Claude : nuance produits vs agent

- **Date** : 2026-04-27
- **Context** : GT a explicitement gardé "Claude Code" dans OdJ final (référence produit Anthropic). Le filtre `\bclaude\b` aveugle aurait rejeté.
- **Rule** : Filtre `\bclaude\b` → **tolérer** "Claude Code", "Claude API", "Claude Pro", "Claude Sonnet/Opus/Haiku" (noms de produits Anthropic). **Interdire** "claude" employé seul, comme suffixe technique ("skill claude"), ou comme acteur ("Claude a produit").
- **Source** : `_lessons-learned-cycle-1.md` ligne 126-137
- **Status** : 🆕 — patch grep avec lookahead négatif proposé
- **Patch applied** : ⏳ à intégrer dans `feedback_mathieu_communication_neutre.md` (memory)

---

## 📝 Sujets ouverts pour cycle 2 (4/05)

- Récupérer le **transcript réunion 27/04** pour affiner les apprentissages
- Tester la **section bonus calendrier** (prochain déplacement) en standard
- Évaluer si la **table décisions à acter** doit être conservée ou implicite
- Décider OdJ généré séparément vs post-traitement brief

---

## 🔄 Pattern d'usage (à valider cycle 2)

1. **Pendant l'exécution** : Sophie produit ses outputs (auto v1 → v2 → v3)
2. **Post GT review** : extraction des diffs entre auto et final GT → fichier `_lessons-learned-cycle-N.md` dans le folder du run
3. **Migration vers learnings/index.md** : entrées formelles avec status / patch applied (ce fichier)
4. **Insights-miner mensuel** (1er du mois 9h) : scan tous les `learnings/index.md` du vault → identifie patterns récurrents (≥3 occurrences) → submission Michel proposition update SKILL.md
5. **Skill-Smith hebdo dim 18h** : audit qualité — vérifier que les nouveaux runs respectent les rules patchées (regression check)

---

*Index créé 2026-04-28 (Vague 3+ plan vault audit `ok-en-gros-je-elegant-hopcroft.md`). POC pour le pattern "learnings append-only par skill". Si cycle 2 Mathieu confirme la valeur du format, à répliquer sur Jean / Pierre / Adèle / Théo / Camille / Lola / Bruno / Diane.*
