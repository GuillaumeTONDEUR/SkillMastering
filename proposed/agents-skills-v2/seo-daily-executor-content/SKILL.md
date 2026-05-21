---
name: seo-daily-executor-content
description: >
  Exécute automatiquement toutes les optimisations de contenu SEO listées dans la daily note
  NeedHelp. Parse la section '📈 Optimisations de contenu' de raw/daily/YYYY-MM-DD.md, détecte
  les tâches non cochées [ ], extrait URL + overlaps + objectif de différenciation, puis
  chaîne le skill seo-qat-writer pour chaque tâche. Sauvegarde les outputs dans
  projects/theo-seo/articles/ et met à jour la daily note avec [x] + lien vers le contenu
  généré. Déclencher quand l'utilisateur dit 'run le daily executor contenu',... Use when the
  user asks to execute, audit, generate, prioritize, or improve work that clearly matches seo
  daily executor content, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `seo-daily-executor-content` workflow or asks for a concrete NeedHelp deliverable in the `seo daily executor content` domain.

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

# SEO Daily Executor — Content Optimizations

Ce skill automatise la 2e brique de la chaîne SEO quotidienne NeedHelp : après que les skills de priorisation ont rempli la daily note avec les optimisations de contenu prioritaires, ce skill lit la note, génère tous les contenus via `seo-qat-writer`, et met à jour la daily note avec les liens vers les fichiers produits.

**À lire avant** : `needhelp-brand-context` (contexte marque), `seo-qat-writer` (pour connaître le format d'output attendu).

---

## Quand déclencher

- **Scheduled task** : `seo-daily-executor-run` lun-ven 9h15
- **Manuel** : l'utilisateur dit "run le daily executor", "génère les contenus SEO du jour", "exécute la daily note"
- **Post-priorisation** : automatiquement après que la brique de priorisation SEO a mis à jour la daily

---

## Pipeline complet

```
INPUT : raw/daily/YYYY-MM-DD.md
    ↓
MODULE 1 — Parse la daily note (extraction des tâches [ ] optim contenu)
    ↓
MODULE 2 — Déduplication (vérifier si output déjà existant)
    ↓
MODULE 3 — Pour chaque tâche : dispatcher vers seo-qat-writer avec brief extrait
    ↓
MODULE 4 — Sauvegarde outputs (naming convention stricte)
    ↓
MODULE 5 — Mise à jour daily note ([ ] → [x] + lien)
    ↓
MODULE 6 — Récap Slack (push dans channel growth)
```

---

## MODULE 1 — Parsing de la daily note

### Input

Fichier : `raw/daily/YYYY-MM-DD.md` (date du jour) — chemin relatif au vault monté (`/mnt/D:--Codex/` en session Cowork, préfixe de session dynamique)

Windows path pour référence : `D:\Codex\raw\daily\YYYY-MM-DD.md`

### Ce qu'il faut extraire

Chercher la section qui commence par `### 📈 Optimisations de contenu` (ou similaire avec mot-clé "optimisations de contenu").

Pour chaque ligne qui commence par `- [ ] **[`/content/...`]`, extraire :

| Champ | Regex / heuristique |
|-------|---------------------|
| `url_path` | Entre les premiers `` ` `` : `/content/article/fixation-murale-carrelage` |
| `url_full` | Dans le premier `(https://...)` |
| `word_count_current` | Pattern `(\d[\d\s]*)\s*mots` |
| `overlaps` | Pattern `overlap(s)?\s*(?:fort(s)?)?\s*:?\s*([^—]+)` — liste de tuples (URL, sim=%) |
| `keywords` | Pattern `mots-clés(?:\s*actuels)?\s*:\s*([^—]+)` |
| `objectif` | Texte après `**Objectif**\s*:` jusqu'au point final ou saut de ligne |
| `sections_a_ajouter` | Pattern `Sections? à ajouter\s*:\s*` puis segments (a), (b), (c) |
| `liens_internes_demandes` | Mentions de `/content/...` dans la directive |

### Règles de filtrage

1. **Ignorer** les tâches déjà cochées `[x]`
2. **Ignorer** les tâches qui contiennent déjà un lien vers `projects/theo-seo/articles/` (sécurité double-run)
3. **Dédupliquer** : si un fichier `projects/theo-seo/articles/YYYY-MM-DD_<type>_<slug>.md` existe déjà pour aujourd'hui avec le même slug → skip et juste mettre [x] + lien existant
4. **Limiter** à 4 optimisations maximum par run (sécurité rate limit)

---

## MODULE 2 — Déduplication et préflight

Pour chaque tâche extraite :

1. Générer le slug à partir de `url_path` : `fixation-murale-carrelage` → slug
2. Déterminer le `type` de page (comment / prix / info / blog / transac) d'après le brief :
   - Si "tableau prix" ou "budget" ou "tarifs" dans l'objectif → `prix`
   - Si "comment" ou "étapes" ou "DIY" → `comment`
   - Si "qu'est-ce que" ou "guide" + angle informatif → `info`
   - Sinon → `info` par défaut
3. Construire le chemin de sortie : `projects/theo-seo/articles/YYYY-MM-DD_<type>_<slug>.md`
4. Si fichier existe déjà → marquer la tâche comme "déjà traitée", passer au Module 5 directement pour cette tâche

---

## MODULE 3 — Dispatch vers seo-qat-writer

Pour chaque tâche restante, invoquer le skill `seo-qat-writer` avec un prompt structuré :

### Template de brief (à adapter par tâche)

```
Tu rédiges un article SEO complet pour NeedHelp.com selon la méthode QAT.

## Contexte
Article cible : {url_path}
Version actuelle : {word_count_current} mots
Overlaps identifiés (à différencier) :
{list des overlaps avec sim=%}

## Objectif de différenciation
{objectif extrait de la daily}

## Plan imposé (sections à ajouter)
{sections_a_ajouter extraites}

## Contraintes QAT
- Longueur cible : {2500-3500 pour comment/prix, 2200-2700 pour info}
- ZÉRO tiret cadratin
- Vouvoiement
- Pas de concurrents (Yoojo, Frizbiz, MesBonsPros, Ring Twice, Stootie)
- 8-12 liens internes tissés DANS LE TEXTE (pas de liste en fin)
- Liens internes suggérés : {liens_internes_demandes}
- Enseignes partenaires autorisées : Castorama, Brico Dépôt, IKEA
- Minimum 5 sources (service-public.fr, capeb.fr, economie.gouv.fr, anah.gouv.fr)
- Auteur : Guillaume T., Expert {vertical}, NeedHelp | Date : {today}
- Année 2026 mentionnée 15+ fois

## Livrable
Écris le fichier final à :
{output_path}

Passe le MODULE 5bis (anti-hallucination) avant sauvegarde.
```

### Parallélisation

Lancer les tâches **en parallèle** via des sous-agents (Agent tool, subagent_type: general-purpose) — une tâche = un agent. Permet de traiter 4 articles en ~3 minutes au lieu de 15.

### Sécurités

- Ne **jamais** laisser un sous-agent réécrire la daily note ou d'autres fichiers du vault en dehors de `projects/theo-seo/articles/`
- Préciser explicitement dans le prompt : "N'écris QUE dans le chemin indiqué. Ne touche à aucun autre fichier."

---

## MODULE 4 — Sauvegarde des outputs

Convention de nommage stricte :

```
projects/theo-seo/articles/YYYY-MM-DD_<type>_<slug>.md
```

Exemples :
- `2026-04-14_comment_fixation-murale-carrelage.md`
- `2026-04-14_prix_prix-renovation-salle-de-bain.md`
- `2026-04-14_info_services-a-domicile-france.md`

Vérifier qu'il n'y a pas de typos dans le slug (ex. "repaire" au lieu de "reparer"). Si typo détectée après génération, renommer avant d'enregistrer le lien dans la daily note.

---

## MODULE 5 — Mise à jour de la daily note

**CRITIQUE** : cette étape doit préserver TOUT le reste de la daily note (sections Ads, Slack Intel, Todo Général, etc.).

### Procédure

1. **Lire** la daily note en intégralité avec `Read`
2. Pour chaque tâche traitée, faire un `Edit` avec `old_string` qui contient toute la ligne `- [ ] **[...]` jusqu'au point final de la directive
3. `new_string` :
   ```
   - [x] **[`{url_path}`]({url_full})** — ✅ Contenu final : [`projects/theo-seo/articles/{filename}`](../outputs/seo-articles/{filename}) — {mots} mots. {résumé 1-phrase de la différenciation appliquée}.
   ```
4. Vérifier après édition : la longueur totale du fichier ne doit PAS diminuer de plus que la somme des anciennes lignes + 500 caractères de marge (safety check)

### Safety check post-édition

```
word_count_before = len(daily_note_original_content)
word_count_after = len(daily_note_new_content)
delta = word_count_after - word_count_before
expected_delta = sum(len(new_line) - len(old_line) for each task)
if abs(delta - expected_delta) > 500:
    → ALERTE : restaurer backup, ne pas commit, prévenir l'utilisateur
```

Garder une copie dans `raw/daily/_backup/YYYY-MM-DD_pre-executor.md` avant édition.

---

## MODULE 6 — Récap Slack

À la fin du run, poster dans le channel Slack growth NeedHelp (via `mcp__6533521f-...__slack_send_message`) un message formaté :

```
🤖 SEO Daily Executor — Content (YYYY-MM-DD)

✅ {N} contenus générés, prêts à pousser dans Sanity :

1. 📄 {url_path_1} ({mots} mots) — {résumé différenciation}
   → projects/theo-seo/articles/{filename_1}

2. 📄 {url_path_2} ({mots} mots) — {résumé différenciation}
   → projects/theo-seo/articles/{filename_2}

[...]

⏭️ Prochaine étape : valider + coller dans Sanity (CMS).
📊 Daily note à jour : raw/daily/YYYY-MM-DD.md
```

Si 0 tâche à traiter (tout déjà cocké) → message minimal "Rien à faire, toutes les optims sont déjà traitées."

Si erreur sur une tâche → inclure 🔴 avec le message d'erreur pour cette ligne, mais **continuer** avec les autres tâches.

---

## Gestion des erreurs

| Cas | Action |
|-----|--------|
| Daily note introuvable | Stopper, message Slack "Pas de daily note pour aujourd'hui, skip" |
| Section "Optimisations de contenu" absente | Stopper, message Slack "Pas d'optims de contenu à traiter" |
| Sous-agent échoue sur 1 tâche | Continuer avec les autres, marquer la tâche en erreur dans le récap Slack |
| Fichier output déjà existant | Ne pas regénérer, juste cocher [x] + lier |
| URL target 404 | Générer quand même (l'article est peut-être à créer), signaler dans le récap |
| Plus de 4 tâches [ ] | Traiter les 4 premières, signaler le reste pour run manuel |

---

## 🗂️ Vault Integration

Fichiers lus/écrits par ce skill :

| Fichier | Lecture | Écriture |
|---------|---------|----------|
| `raw/daily/YYYY-MM-DD.md` | ✅ | ✅ (maj [x] + liens) |
| `raw/daily/_backup/YYYY-MM-DD_pre-executor.md` | - | ✅ (backup avant édit) |
| `projects/theo-seo/articles/YYYY-MM-DD_<type>_<slug>.md` | ✅ (dedup) | ✅ (via sous-agent) |
| `raw/integrated/Contexte/NeedHelp-Brand-Context.md` | ✅ (chargé par seo-qat-writer) | - |
| `wiki/seo-registry.md` | - | ✅ (ajout mots-clés post-génération) |

---

## Exemple de run

**Input** (extrait daily 2026-04-14) :
```
### 📈 Optimisations de contenu
- [x] /content/article/fixation-murale-carrelage — déjà fait
- [ ] /content/article/changer-reparer-chasse-eau — objectif remplacement mécanisme...
- [ ] /content/article/prix-renovation-salle-de-bain — objectif densité chiffrée...
```

**Output attendu** :
1. 2 sous-agents parallèles générant les contenus
2. 2 fichiers créés dans `projects/theo-seo/articles/`
3. Daily note mise à jour (les 2 [ ] → [x] + liens)
4. Message Slack récap avec les 2 liens + résumés

---

## Checklist de fin de run

- [ ] Tous les outputs sont dans `projects/theo-seo/articles/` avec le bon naming
- [ ] La daily note contient uniquement des [x] pour les tâches traitées
- [ ] Le reste de la daily note (Ads, Slack Intel, BP Weekly) est INTACT
- [ ] Backup créé dans `raw/daily/_backup/`
- [ ] Récap Slack posté avec les liens
- [ ] Aucun lien externe n'a été ajouté (que des liens relatifs vers `raw/outputs/`)

---

## 🔔 Remontée daily Théo — OBLIGATOIRE (cf `projects/theo-seo/AGENTS.md`)

En plus de la checklist ci-dessus, **après chaque output produit** appender dans `raw/daily/YYYY-MM-DD.md` :

### A. Section `### 🔍 Théo (SEO)` (zone Actionnable)

Pour chaque article généré, ajouter une ligne :
```markdown
- [ ] **Refresh [slug-page]** — [1 ligne description] → [lien output relatif]
- [ ] **Push Sanity [slug-page]** — prêt à pousser (#44→#45) → [lien markdown relatif]
```

Règles :
- Un `- [ ]` par page — **jamais grouper** plusieurs slugs dans un seul item
- Lien vers le fichier output réel (`projects/theo-seo/articles/...`), pas un dossier
- Si aucun output produit → ne rien appender

### B. Zone Live (zone basse `## 🪵 Live & log`)

Ajouter une ligne par run :
```
HH:MM | théo | [résumé run #38] → [lien output]
```

### C. Régression connue 2026-05

Le non-respect de cette règle a causé l'incident 07/05 (5 refresh proposals jamais remontées au daily, GT a dû les détecter manuellement). Cette règle est **non-négociable** et doit être appliquée même si le run est partiel ou échoue partiellement.
