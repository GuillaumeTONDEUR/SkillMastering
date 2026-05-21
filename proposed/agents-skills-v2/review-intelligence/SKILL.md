---
name: review-intelligence
description: >
  Extrait la valeur marketing et opérationnelle des avis clients NeedHelp. Déclencher quand
  l'utilisateur dit "analyse les avis", "review analysis", "avis clients", "verbatims", "NPS",
  "sentiment analysis", "que disent les clients", "retours clients", ou uploade un batch
  d'avis/reviews. Use when the user asks to execute, audit, generate, prioritize, or improve
  work that clearly matches review intelligence, especially NeedHelp growth, SEO, Ads, CRM,
  data, marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic
  definitions, unrelated one-off questions, simple factual lookups, or when another more
  specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `review-intelligence` workflow or asks for a concrete NeedHelp deliverable in the `review intelligence` domain.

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

# Review Intelligence — NeedHelp

## Quand utiliser ce skill

Pour transformer un batch d'avis clients en insights actionnables : contenu marketing, alertes qualité, amélioration produit.

## Dépendances

Charge `needhelp-brand-context`. Alimente `ad-creative-refresher` (nouveaux angles), `landing-page-copywriter` (social proof), `newsletter-content-generator` (témoignages).

## Instructions

### Input

Avis clients en texte brut, CSV (colonnes : texte, note, catégorie, ville, date, prestataire_id), ou copier-coller.

### Output

```
## ⭐ Review Intelligence — [Période / Catégorie]
**Base analysée** : X avis | **Note moyenne** : X.X/5 | **Sentiment global** : [Positif/Mixte/Négatif]

### 📊 Répartition
| Note | Volume | % |
|------|--------|---|
| 5★ | X | X% |
| 4★ | X | X% |
| 3★ | X | X% |
| 2★ | X | X% |
| 1★ | X | X% |

### 🟢 Top 5 thèmes positifs
| Thème | Fréquence | Verbatim représentatif |
|-------|-----------|----------------------|
| Rapidité d'intervention | X mentions | "[verbatim court]" |
| Qualité du travail | X mentions | "[verbatim court]" |
| [thème] | X mentions | "[verbatim court]" |

### 🔴 Top 5 thèmes négatifs
| Thème | Fréquence | Sévérité | Verbatim représentatif |
|-------|-----------|----------|----------------------|
| [thème] | X mentions | 🔴/🟡 | "[verbatim court]" |

### 🎯 Assets marketing extraits
**Pour les ads :**
- "[Verbatim court et percutant]" — [Prénom], [Ville]
- "[Verbatim]" — [Prénom], [Ville]
- Angle découvert : "[thème récurrent à exploiter en accroche]"

**Pour les landing pages :**
- Chiffre clé : "X% mentionnent [thème positif]"
- Témoignage formaté : [verbatim + contexte]

**Pour les emails :**
- Snippet : "[verbatim court]"

### ⚠️ Alertes qualité
[Si des patterns négatifs récurrents sont détectés par catégorie/prestataire/zone]
- 🔴 [Alerte critique — ex: "3 avis négatifs consécutifs sur prestataire #X"]
- 🟡 [Alerte modérée — ex: "Thème 'retard' en hausse de 20% ce mois"]

### 💬 Réponses suggérées aux avis négatifs
**Avis type : "[résumé du problème]"**
Réponse : "[réponse empathique + solution + ouverture]"
```

### Règles

1. **Verbatims réels uniquement** — ne jamais reformuler un avis pour le rendre "meilleur". Sélectionner les meilleurs tels quels
2. **Anonymiser** — ne jamais inclure le nom complet d'un client. Prénom + ville suffisent
3. **Sévérité proportionnelle** — 2 avis négatifs sur 200 ne sont pas une crise. Contextualiser avec le volume
4. **Actionnable** — chaque section doit mener à une action concrète (nouveau hook ad, réponse à poster, alerte CS)

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Tone of voice, catégories de service, arguments marketing clés
2. `wiki/concepts/marketplace/ton-de-marque-needhelp.md` — Style d'écriture et positionnement pour adapter les témoignages
3. `wiki/index.md` — Catalogue wiki pour référencer les thèmes clients découverts précédemment

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger les thèmes positifs/négatifs identifiés, les verbatims extraits, les alertes qualité soulevées, et les assets marketing générés pour les autres équipes
