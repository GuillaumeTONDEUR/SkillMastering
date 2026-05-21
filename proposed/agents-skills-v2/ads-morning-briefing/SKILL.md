---
name: ads-morning-briefing
description: >
  ⚠️ **DEPRECATED 2026-04-29** — GT a décidé d'arrêter d'utiliser MCP Notion (cf memory
  feedback_no_notion.md). Le brief Ads quotidien est désormais produit par Adèle /
  `adele-ads-morning` en output local dans `projects/adele-ads/briefs/YYYY-MM-DD_brief-ads.md`
  + résumé Slack #ads_growth — sans Notion. Ce skill est conservé en référence mais ne doit
  plus être invoqué. Le cron qui le déclenchait (`pierre-ads-agent-morning`) a été archivé
  2026-04-29. Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches ads morning briefing, especially NeedHelp growth, SEO, Ads, CRM, data,
  marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `ads-morning-briefing` workflow or asks for a concrete NeedHelp deliverable in the `ads morning briefing` domain.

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

# Ads Morning Briefing → Notion ⚠️ DEPRECATED

## ⚠️ RÈGLE CRITIQUE — Délai de conversion 7j (à appliquer AVANT toute analyse)

NeedHelp a un **délai de conversion ~7 jours**. Toute reco CPA / conversion / ROAS doit respecter la fenêtre temporelle :

| Fenêtre | Âge des données | Usage autorisé |
|---------|-----------------|----------------|
| **S-0** (semaine en cours) | 0–6j | ❌ Pas d'analyse CPA/conv. Données non consolidées. |
| **S-1** (semaine précédente) | 7–13j | ❌ Pas d'analyse CPA/conv. Les conversions continuent d'arriver. Seules les métriques instantanées (CTR, CPC, impressions, Quality Score, Ad Strength, search terms) sont lisibles. |
| **S-2** | 14–20j | ⚠️ Premier seuil exploitable avec précaution. |
| **S-3 et au-delà** | 21j+ | ✅ Données fiables pour décisions CPA/ROAS. |

**À appliquer systématiquement dans chaque brief :**
1. Avant toute reco CPA/conv/ROAS → vérifier la fenêtre temporelle des données.
2. **Jamais** de reco corrective (pause campagne, kill KW, baisse enchères) sur la base d'une métrique S-0 ou S-1 impliquant des conversions.
3. Pour les tendances (CPA qui dérive) : exclure S-0 et S-1 du calcul, recalculer à partir de S-2.
4. Toujours préciser la fenêtre d'analyse dans les recos (ex : "CPA moyen S-3 à S-11 : 34€").
5. Exception : un signal sur **4+ semaines incluant S-2 et antérieures** reste exploitable (ex : campagne 0 conv sur 11 semaines).
6. Dans la section "Todo du jour" du brief : ne mettre d'action corrective basée sur CPA/conv que si la donnée est S-2 ou antérieure.

---

Ce skill transforme le rapport Google Ads quotidien en une page Notion actionnable en moins de 2 minutes. Il analyse le rapport, extrait ce qui compte vraiment, et crée la page directement via MCP Notion.

## Dépendances

- MCP Notion : `mcp__15a880cf-e345-4764-9508-4f14eb334470__notion-create-pages`
- Database cible : `25a27761-8fef-806b-b81d-f69a19aa1d05` (Suivi Semaine NeedHelp)
- Pas besoin de charger needhelp-brand-context pour ce skill — le contexte ads est auto-suffisant.

## Instructions

### Étape 1 — Extraire les données clés du rapport

Lire le rapport collé et extraire systématiquement :

**Métriques globales**
- Health Score (ex: 66/100, Grade C)
- J-1 : coût, clics, conv, CTR, CPC, CPA, ROAS
- 7j : coût, clics, conv, CPA, ROAS
- Pacing mensuel (sous-dépense / sur-dépense / aligné)

**Alertes critiques** (🔴 = urgent, 🟠 = important)
- Campagnes bridées par budget (Budget Lost > 20%)
- Campagnes perdant IS sur qualité/enchère (Rank Lost > 20%)
- Brand IS < 80%
- QS ≤5 avec budget significatif (> 10€)

**Mots-clés à couper** (coût sans conversion)
- Extraire la liste complète des ❌ du rapport Search Term Intelligence

**Mots-clés stars** (convertissent — vérifier couverture Exact)
- Extraire les ⭐ avec ROAS > 5 ou conv > 1 en priorité

**Concurrence** (War Room)
- Parts de voix concurrents si disponibles

**Actions briefing exécutif**
- Extraire les actions prioritaires déjà identifiées par le script (SCALE, DÉFENSE, COUPER, etc.)

---

### Étape 2 — Construire l'analyse et la todo

Avant de créer la page, synthétiser en interne :

**Todo du jour** (max 5 actions, ordonnées par impact €)
Chaque action doit être : concrète, réalisable dans la journée, avec la campagne ou le mot-clé concerné.

Exemples de formulation :
- "Augmenter budget FR_70_Cat_Moving_ACQ — perd 11.96% IS budget"
- "Exclure en négatif : 'allovoisins' (37€ gaspillés, 0 conv)"
- "Hausser enchères brand FR_77_NH_ImpressionCible_B2B2C — IS 12% seulement"
- "Améliorer QS allovoisin (QS1, 169€) — revoir annonce + LP"
- "Réduire Broad Match (-20%) — CPA +178% vs Exact"

**Points de vigilance** (à surveiller mais pas urgent aujourd'hui)
- Nouveaux mots-clés apparus (🆕) avec coût sans conv
- Concurrents agressifs (Yoojo IS > 25%)
- CPC en inflation sur des termes stratégiques

---

### Étape 3 — Créer la page Notion

Utiliser `mcp__15a880cf-e345-4764-9508-4f14eb334470__notion-create-pages` avec :

**Propriétés de la page**
```
Parent database : 25a27761-8fef-806b-b81d-f69a19aa1d05
Name            : "📊 Brief Ads — [JJ/MM/AAAA]"  (date du rapport, pas aujourd'hui si différente)
Select (Type)   : "Adwords"
Status          : "Not started"
Date            : date du rapport (start = date J-1 couverte)
```

**Structure du contenu de la page** (dans cet ordre exact)

```
## 🏥 Health Score
[Score]/100 — Grade [X] | [emoji couleur selon score : 🟢>80 / 🟠 60-80 / 🔴<60]
J-1 : [coût]€ | [conv] conv | CPA [X]€ | ROAS [X] | CTR [X]%
7j  : [coût]€ | [conv] conv | CPA [X]€ | ROAS [X]
Pacing : [X]% — [🟢 OK / 🟡 Sous-dépense / 🔴 Sur-dépense]

---

## ✅ Todo du jour
☐ [Action 1 — la plus urgente, campagne + chiffre clé]
☐ [Action 2]
☐ [Action 3]
☐ [Action 4]
☐ [Action 5]

---

## ⚠️ Alertes
🔴 [Alerte critique 1 — ex: "Budget bridé : FR_70_Cat_Assembly_ACQ — 23.93% IS perdu"]
🟠 [Alerte importante 1]
🟠 [Alerte importante 2]
🏷️ Brand IS [X]% < 80% — risque concurrentiel sur le nom NeedHelp

---

## 💡 Recommandations

### Budget & Scale
- [Campagne à scaler avec justification €]
- [Campagne à réduire ou stopper]

### Quality Score
- [Top 3 mots-clés QS critique à traiter en priorité, avec €gaspillés]
- [Campagnes où IS Rank Lost > 60% — améliorer QS avant d'augmenter enchères]

### Match Type
[Si Broad CPA >> Exact CPA : recommander réduction Broad + réinjection en Exact]

### Brand
[Si IS Brand < 80% : campagne spécifique à corriger + enchère recommandée]

---

## 🗑️ Mots-clés à exclure (négatifs)
[Liste des termes ❌ du rapport, format : "terme" — [coût]€ — campagne]

## ⭐ Mots-clés stars à vérifier en Exact
[Liste des termes ⭐ les plus performants, format : "terme" — [X] conv — ROAS [X]]

---

## ⚔️ Concurrence
[Parts de voix si disponibles]
[Signal d'alerte si concurrent > 25% IS]

---

## 👀 À surveiller
[Mots-clés 🆕 avec coût > 5€ sans conv — pas encore en négatif mais à monitorer]
[Tendances CPC en hausse]
```

---

### Étape 4 — Confirmer et récapituler

Après création de la page, afficher :

```
✅ Brief Ads créé dans Notion

📄 [Lien direct vers la page]
🏥 Health Score : [X]/100 ([Grade])
✅ [X] actions dans la todo
⚠️ [X] alertes
🗑️ [X] négatifs à ajouter
⭐ [X] stars à vérifier en Exact

→ Prochaine étape : ouvrir la page et cocher les actions au fil de la journée.
```

---

## Règles

1. **Todo = actions du jour uniquement** — pas de stratégie long terme dans la todo. Les reco long terme vont dans "Recommandations", pas dans les checkboxes.
2. **Ordonner par impact €** — l'action qui fait perdre le plus d'argent ou qui récupère le plus de budget en premier.
3. **Toujours inclure le chiffre** — chaque action doit avoir un nombre (€ gaspillés, % IS perdu, etc.). Une todo sans chiffre ne convainc pas.
4. **Max 5 actions dans la todo** — au-delà, c'est irréaliste pour une journée. Le reste va dans "À surveiller".
5. **Ne pas re-expliquer le rapport** — l'utilisateur l'a déjà reçu. La valeur ajoutée est la synthèse + la priorisation, pas la retranscription.
6. **Créer la page sans demander confirmation** — dès que le rapport est collé et que ce skill est déclenché, créer directement. Montrer l'aperçu après coup si besoin.
7. **Date du rapport ≠ aujourd'hui** — le rapport couvre J-1. La page Notion doit refléter la date couverte par les données (J-1), pas la date de création.

---

## 🗂️ Vault Integration

### Lire AU DÉMARRAGE (obligatoire)
1. `wiki/entities/tools/google-ads.md` — Config Ads, campagnes actives
2. `wiki/concepts/ads/google-ads-needhelp-strategy.md` — CPA cibles, stratégie
3. `projects/adele-ads/data/daily/` — CSVs du jour (sync Drive folder `1Zi39v-NVKNCNrheIpDiP9yP2BbnGMJLy`). Sub-folder legacy `AdWords_Obsidian_CSV/` à fallback si nouveau path vide pendant transition
4. `wiki/synthesis/MASTER_ROADMAP-DAILY.md` — statut Adèle + décisions Tier 2 du jour
5. `wiki/synthesis/google-ads-q1-audit-2026.md` (si existe) — audit Q1 référence baseline

### Écrire APRÈS production
1. Brief → `projects/adele-ads/briefs/YYYY-MM-DD_brief-ads.md`
2. Page Notion → via MCP Notion
3. Daily note → `raw/daily/YYYY-MM-DD.md`

### 🔴 Section obligatoire dans le brief (V1.3 plan vault audit, ajouté 2026-04-28)

**Audit V1.3 P12.1 (28/04) constate Adèle = 0/4 conformité P12.2 sur les briefs ads récents** (cf [submission healthcheck](../../projects/michel-system/submissions/2026-04-28_p12-1-wiki-integration-healthcheck.md)).

**Règle stricte** : tout brief ads (`projects/adele-ads/briefs/YYYY-MM-DD_brief-ads.md`) DOIT contenir en fin de document une section :

```markdown
## 📚 Sources wiki consultées

- [google-ads-needhelp-strategy](../../wiki/concepts/ads/google-ads-needhelp-strategy.md) — CPA cibles, stratégie baseline
- [google-ads.md (entité tool)](../../wiki/entities/tools/google-ads.md) — Config campagnes
- [MASTER_ROADMAP-DAILY](../../wiki/synthesis/MASTER_ROADMAP-DAILY.md) — Statut Adèle + décisions Tier 2 du jour
- [growth-3-0-roadmap-q2-2026](../../wiki/synthesis/growth-3-0-roadmap-q2-2026.md) — P9 Ads restructuration profonde (5 sous-axes)
{si analyse concurrentielle dans le brief}
- [wiki/entities/competitors/{concurrent}](../../wiki/entities/competitors/yoojo.md) — Données concurrent X

{Si Adèle ne trouve pas de page pertinente}
- ⚠️ wiki-orphan: true — sujet non couvert, flag pour Wiki-Gardener
```

**Frontmatter obligatoire** :
```yaml
wiki_citations:
  - wiki/concepts/ads/google-ads-needhelp-strategy.md
  - wiki/synthesis/MASTER_ROADMAP-DAILY.md
```

Cette règle s'applique au prochain run cron 9h (29/04 ou suivant).
