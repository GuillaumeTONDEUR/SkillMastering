---
name: seo-tech-corrections-writer
description: >
  Génère le contenu des corrections techniques SEO listées dans la daily note NeedHelp (H1
  manquants + thin content + alt texts manquants). Parse la section '🔧 Corrections techniques'
  de raw/daily/YYYY-MM-DD.md, détecte les tâches non cochées [ ], et produit pour chaque page
  : un H1 optimisé ≤65 car, une meta description ≤155 car, un corps 350-450 mots structuré
  (H2), et les alt texts des images. Sauvegarde dans
  projects/theo-seo/articles/YYYY-MM-DD_tech-corrections_<batch>.md et met à jour la daily
  note.... Use when the user asks to execute, audit, generate, prioritize, or improve work
  that clearly matches seo tech corrections writer, especially NeedHelp growth, SEO, Ads, CRM,
  data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `seo-tech-corrections-writer` workflow or asks for a concrete NeedHelp deliverable in the `seo tech corrections writer` domain.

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

# SEO Tech Corrections Writer — NeedHelp

Ce skill produit le contenu nécessaire pour corriger les pages Sanity avec défauts techniques (H1 manquant, thin content <150 mots, images sans alt). Plus léger que `seo-qat-writer` : pas de recherche concurrentielle, pas de longue rédaction QAT, juste du contenu court et bien calibré pour combler les défauts techniques tout en gardant la cohérence de ton NeedHelp.

**À lire avant** : `needhelp-brand-context` (ton, enseignes partenaires, CTA standards).

---

## Quand déclencher

- **Scheduled task** : `seo-daily-executor-run` lun-ven 9h15 (chaînage après `seo-daily-executor-content`)
- **Manuel** : "run les corrections techniques", "génère les H1 manquants", "traite les tech corrections"

---

## Ce que ce skill fait (et ne fait pas)

### ✅ Fait
- H1 optimisé (≤65 caractères, mot-clé en tête, contient "| NeedHelp" si pertinent)
- Meta description (≤155 caractères, bénéfice utilisateur + mot-clé)
- Corps 350-450 mots structuré avec 3-4 H2 (introduction, gammes/services, pourquoi NeedHelp, CTA)
- Alt texts descriptifs pour chaque image manquante
- 3-4 liens internes tissés dans le texte (pas de liste en fin)

### ❌ Ne fait pas
- Pas d'analyse concurrentielle (trop léger pour ça)
- Pas de FAQ longue (juste 2-3 questions si besoin)
- Pas de source bibliographique étendue
- Pas de rédaction >500 mots (passer à `seo-qat-writer` si besoin)

---

## Pipeline

```
INPUT : raw/daily/YYYY-MM-DD.md
    ↓
MODULE 1 — Parse section '🔧 Corrections techniques' (tâches [ ] uniquement)
    ↓
MODULE 2 — Pour chaque page : contexte léger (crawl page si doute)
    ↓
MODULE 3 — Génération directe (template structuré)
    ↓
MODULE 4 — Agrégation dans un seul fichier batch
    ↓
MODULE 5 — Mise à jour daily note ([ ] → [x] + lien)
    ↓
MODULE 6 — Récap Slack
```

---

## MODULE 1 — Parsing de la daily note

Chercher la section `### 🔧 Corrections techniques` dans `raw/daily/YYYY-MM-DD.md`.

Pour chaque ligne `- [ ] **[`/content/...`]`, extraire :

| Champ | Heuristique |
|-------|-------------|
| `url_path` | Entre backticks après `**[` |
| `url_full` | Dans `(https://...)` |
| `issues` | Liste des problèmes : "H1 manquant", "ultra-thin (N mots)", "N images sans alt" |
| `word_count_current` | Pattern `\((\d+)\s*mots\)` |
| `images_sans_alt` | Pattern `(\d+)\s*images? sans alt` |
| `action_sanity` | Texte après `**Action Sanity**\s*:` (directives spécifiques) |
| `h1_suggested` | Texte entre `"` après `H1` dans l'action Sanity |
| `score_is` | Pattern `Score IS:\d+` |

Filtres :
- Ignorer tâches [x] déjà cochées
- Ignorer tâches avec lien `raw/outputs/` déjà présent
- Limiter à 6 corrections par run (safeguard)

---

## MODULE 2 — Contexte léger

Pour chaque page, NE PAS faire de WebSearch (trop lourd pour corrections techniques). Utiliser :

1. **Crawl local** : si le fichier `projects/theo-seo/monitor/pages/content_<slug>.md` existe, le lire pour comprendre le contexte de la page (catégorie parent, voisinage)
2. **Wiki lookup** : chercher dans `wiki/entities/` ou `wiki/concepts/` si le sujet a déjà été traité
3. **Brand context** : appliquer systématiquement le ton NeedHelp + enseignes partenaires si pertinent (Brico Dépôt, Castorama, IKEA)

Si aucun contexte trouvé → générer en se basant sur l'URL path uniquement + `h1_suggested` de la daily.

---

## MODULE 3 — Génération directe

### Template par page

Pour chaque page, produire ce bloc markdown :

```markdown
## PAGE : {url_path}

**URL Sanity** : {url_full}
**H1** : {titre optimisé ≤65 caractères}
**Meta description** : {description ≤155 caractères}

### Corps de la page

[Intro 80-100 mots — contexte, parcours client, positionnement NeedHelp, ancrer sur l'enseigne/thème]

## {H2 #1 — souvent "Les {gammes/services} en 2026"}

[100-130 mots — descriptif des offres, spécificités de l'enseigne ou du service. Mentionner des gammes RÉELLES uniquement (jamais inventer). Lien interne #1 tissé dans le texte.]

## {H2 #2 — souvent "Pourquoi faire appel à NeedHelp"}

[100-130 mots — bénéfices concrets : artisans sélectionnés et évalués, devis comparatifs, couverture nationale, partenariat enseigne. Lien interne #2 dans le texte.]

## {H2 #3 — souvent "Prix / Tarifs"}

[80-100 mots — fourchettes de prix indicatives pour l'intervention, variation régionale IdF +20-30%, lien interne #3.]

## {H2 #4 — Comment lancer votre projet ou CTA}

[50-80 mots — 3 étapes ou CTA direct vers /posting/*/start]

[CTA final : "Déposez votre demande gratuitement" avec lien]

### Alt text images
- Image 1 : "{descriptif court et contextualisé}"
- Image 2 : "{...}"
[...autant que d'images sans alt...]

---
```

### Règles de contenu

| Règle | Détail |
|-------|--------|
| Longueur corps | 350-450 mots (pas moins, pas plus) |
| Zéro tiret cadratin | Remplacer par virgule, deux-points, point |
| Vouvoiement | Systématique |
| Mentions 2026 | 3-5 fois par page |
| Concurrents | Jamais cités (Yoojo, Frizbiz, MesBonsPros, Ring Twice, Stootie) |
| Enseignes | Castorama, Brico Dépôt, IKEA si pertinent (avec gammes RÉELLES : GoodHome chez Castorama, METOD/PAX/KALLAX chez IKEA, Cooke & Lewis chez Brico Dépôt — jamais inventer) |
| Liens internes | 3-4 par page, tissés dans le texte (pas de liste séparée) |
| CTA | 1 principal par page : `/posting/<service>/start` ou `/content/category` |
| Alt texts | 3-10 mots, contextualisés, sans bourrage mots-clés |

### Templates H1 par type de page

| Type de page (déduit de URL) | Template H1 |
|------------------------------|-------------|
| `/content/<enseigne>/cuisine/...` | "Catalogue cuisine {Enseigne} : pose et installation 2026 \| NeedHelp" |
| `/content/<enseigne>/premium` | "{Enseigne} Premium : artisans qualifiés pour vos travaux \| NeedHelp" |
| `/content/<enseigne>/<produit>/catalogue` | "Catalogue {produit} {Enseigne} : installation 2026 \| NeedHelp" |
| `/content/article/<mot-clé>` | Déduire à partir du mot-clé du path |
| `/content/prestation/<service>` | "{Service capitalisé} : {bénéfice} avec NeedHelp" |

---

## MODULE 4 — Agrégation

Tous les contenus du run sont sauvegardés dans **UN SEUL fichier batch** :

```
projects/theo-seo/articles/YYYY-MM-DD_tech-corrections_<batch-id>.md
```

Exemple : `2026-04-14_tech-corrections_3-pages.md`

Le fichier contient :

```markdown
# Corrections techniques SEO — {date}

Batch de {N} pages corrigées (H1 + meta + corps + alt texts).
Prêt à coller dans Sanity page par page.

---

## PAGE : {url_path_1}
[bloc page complet]

---

## PAGE : {url_path_2}
[bloc page complet]

---
[...]
```

Rationale : un seul fichier à ouvrir pour traiter toutes les corrections d'un coup, efficace en gestion de temps.

---

## MODULE 5 — Mise à jour de la daily note

**CRITIQUE** : préserver l'intégralité du reste de la daily.

### Procédure

1. Lire la daily note complète
2. Créer backup dans `raw/daily/_backup/YYYY-MM-DD_pre-executor.md` (si pas déjà fait par `seo-daily-executor-content`)
3. Pour chaque tâche traitée, `Edit` avec `old_string = "- [ ] ... Score IS:XX."` → `new_string`
4. Après la dernière tâche de la section, ajouter un bloc récapitulatif :

```markdown
> ✅ **Contenu final prêt pour les {N} corrections techniques** → [`projects/theo-seo/articles/{filename}`](../outputs/seo-articles/{filename}) — 1 fichier regroupant H1 + meta + corps 350-450 mots par page + alt texts. Prêt à coller dans Sanity.
```

Si ce bloc existe déjà (re-run), le remplacer et non le dupliquer.

### Safety check

Même règle que `seo-daily-executor-content` : comparer longueur avant/après, si écart aberrant → restaurer backup.

---

## MODULE 6 — Récap Slack

Post unique (ou consolidé avec le récap de `seo-daily-executor-content` si chaîne) :

```
🔧 SEO Daily Executor — Tech Corrections (YYYY-MM-DD)

✅ {N} corrections techniques générées :

1. 🔨 {url_path_1}
   → Issues résolues : H1 manquant + thin content + alt texts
   
2. 🔨 {url_path_2}
   [...]

📄 Fichier unique batch : projects/theo-seo/articles/{filename}
⏭️ Action : ouvrir le fichier, coller H1 + meta + corps dans Sanity page par page.
```

---

## Gestion des erreurs

| Cas | Action |
|-----|--------|
| Daily note introuvable | Stopper, alerter Slack |
| Section "Corrections techniques" absente | Skip, pas d'erreur (normal si pas de correction ce jour) |
| URL 404 | Générer quand même (page peut-être nouvelle), signaler |
| `h1_suggested` non parsable | Générer un H1 via template |
| Enseigne inconnue dans l'URL | Fallback sur template générique |
| >6 corrections | Traiter les 6 premières, signaler le reste |

---

## 🗂️ Vault Integration

| Fichier | Lecture | Écriture |
|---------|---------|----------|
| `raw/daily/YYYY-MM-DD.md` | ✅ | ✅ (maj [x] + bloc récap) |
| `raw/daily/_backup/YYYY-MM-DD_pre-executor.md` | - | ✅ (si absent) |
| `projects/theo-seo/articles/YYYY-MM-DD_tech-corrections_<batch>.md` | - | ✅ |
| `projects/theo-seo/monitor/pages/content_<slug>.md` | ✅ (si dispo, contexte) | - |
| `raw/integrated/Contexte/NeedHelp-Brand-Context.md` | ✅ (ton, enseignes) | - |

---

## Checklist de fin de run

- [ ] Fichier batch créé dans `projects/theo-seo/articles/` avec naming `YYYY-MM-DD_tech-corrections_<N>-pages.md`
- [ ] Toutes les tâches `🔧 Corrections techniques` sont cochées [x]
- [ ] Bloc récapitulatif `> ✅ Contenu final prêt` ajouté dans la daily note
- [ ] Reste de la daily (sections Ads, BP Weekly, Slack Intel) INTACT
- [ ] Backup créé avant édition
- [ ] Récap Slack posté
- [ ] Aucun nom de gamme/produit inventé (vérifier via WebSearch si doute)
- [ ] 2026 mentionné plusieurs fois par page
- [ ] Zéro tiret cadratin

---

## 🔔 Remontée daily Théo — OBLIGATOIRE (cf `projects/theo-seo/AGENTS.md`)

En plus de la checklist ci-dessus, **après chaque batch de corrections produit** appender dans `raw/daily/YYYY-MM-DD.md` :

### A. Section `### 🔍 Théo (SEO)` (zone Actionnable)

Pour chaque page corrigée, ajouter une ligne :
```markdown
- [ ] **Tech corrections [slug-page]** — H1/meta/350-450 mots/alt-texts → [lien batch relatif]
```

Règles :
- Un `- [ ]` par page corrigée — **jamais grouper** dans un seul item
- Lien vers le fichier batch (`projects/theo-seo/articles/YYYY-MM-DD_tech-corrections_<N>-pages.md`)
- Si aucune correction produite → ne rien appender

### B. Zone Live (zone basse `## 🪵 Live & log`)

Ajouter une ligne par run :
```
HH:MM | théo | [résumé run #39 — N pages corrigées] → [lien batch]
```

### C. Régression connue 2026-05

Le non-respect de cette règle a causé l'incident 07/05 (5 refresh proposals jamais remontées au daily, GT a dû les détecter manuellement). Cette règle est **non-négociable** et doit être appliquée même si le run est partiel ou échoue partiellement.
