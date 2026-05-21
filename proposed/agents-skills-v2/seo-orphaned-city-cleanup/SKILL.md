---
name: seo-orphaned-city-cleanup
description: >
  Supprime TOUS les liens vers les villes du maillage interne dans les fichiers crawlés de
  seo-monitor/pages/. Le maillage doit être organisé par SERVICE uniquement, jamais par ville.
  Déclencher quand l'utilisateur dit "nettoie les villes", "supprime les villes du maillage",
  "no city links", "city cleanup", "clean cities", "remove all city references", ou
  AUTOMATIQUEMENT après chaque scan SEO (deep_scan). Exécuter aussi quand on voit des liens
  type /content/prestation/[service]/[ville]-[codepostal] dans les... Use when the user asks
  to execute, audit, generate, prioritize, or improve work that clearly matches seo orphaned
  city cleanup, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity,
  or orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `seo-orphaned-city-cleanup` workflow or asks for a concrete NeedHelp deliverable in the `seo orphaned city cleanup` domain.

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

# SEO Orphaned City Cleanup

## Objectif

Supprimer **TOUS les liens internes pointant vers des pages de ville** dans les fichiers crawlés (`projects/theo-seo/monitor/pages/*.md`). Le maillage restant doit être organisé uniquement par **SERVICE** (plomberie, électricité, menuiserie, etc.), jamais par ville.

## Pourquoi

Les pages de ville (`/content/prestation/[service]/[ville]-[codepostal]`) polluent le maillage interne :
- Elles sont orphelines, avec peu de valeur SEO
- Elles diluent l'autorité des pages de service
- Le maillage doit favoriser la structure par SERVICE, pas par LOCALISATION
- Aucun lien interne ne doit mentionner une ville dans le maillage

## Patterns cibles

Deux patterns de liens ville existent sur le site :

```
/content/prestation/[service]/[ville]-[codepostal]    ← pages de service par ville
/content/trade/[metier]/[ville]-[codepostal]          ← pages de métier par ville
```

NE PAS toucher : `/content/article/[sujet]/[mois]-[année]` (ce sont des dates, pas des villes)

Exemples concrets :
- `/content/prestation/insulation/poitiers-86000`
- `/content/prestation/air-conditioning/cannes-06400`
- `/content/trade/interior-carpenter/dijon-21000`
- `/content/trade/electrician/bordeaux-33000`
- `https://needhelp.com/content/trade/plumber/lyon-69001`

Ces liens apparaissent dans deux sections de chaque fichier crawlé :
1. **Index Maillage (Live URLs)** : `- https://needhelp.com/content/prestation/...` ou `trade/...`
2. **Maillage Vault (Références relatives)** : `- [Ville](/content/prestation/...)` ou `trade/...`

## Pipeline (4 étapes)

### Étape 1 — Scanner les fichiers crawlés

Chemin : `projects/theo-seo/monitor/pages/*.md`

Exécuter le script `scripts/cleanup_city_links.py` qui :
- Scanne tous les fichiers `.md` du dossier
- Détecte les deux patterns (URL complète et lien markdown relatif)
- Compte le nombre total de liens ville à supprimer

### Étape 2 — Supprimer les liens ville

Pour chaque fichier :
- Supprimer les lignes `- https://needhelp.com/content/prestation/[service]/[ville]-[codepostal]`
- Supprimer les lignes `- [Ville](/content/prestation/[service]/[ville]-[codepostal])`
- Supprimer le header `### Autres villes` s'il devient vide
- Supprimer le `H3 : Autres villes` de la structure Hn
- Mettre à jour `internal_links_count` dans le frontmatter
- Mettre à jour le compteur `_Total : X liens internes (Y uniques)_`
- Nettoyer les doubles lignes vides

### Étape 3 — Vérifier le nettoyage

Après exécution, vérifier avec :
```bash
grep -roh "/content/prestation/[^/]*/[a-z].*-[0-9]\{4,5\}" seo-monitor/pages/*.md | wc -l
```
Résultat attendu : **0**

Spot-check un fichier au hasard pour confirmer visuellement.

### Étape 4 — Rapport et vault

Produire un rapport dans `projects/theo-seo/articles/city-cleanup-report-YYYY-MM-DD.md` :

```markdown
# SEO City Link Cleanup Report
Date: YYYY-MM-DD

## Résumé
- Fichiers scannés: X
- Fichiers modifiés: Y
- Liens supprimés: Z
- Villes trouvées: N

## Vérification
- Liens ville restants: 0 ✅

## Villes nettoyées
[liste complète]
```

## Script

Le script Python est dans `scripts/cleanup_city_links.py`. Il fait tout le pipeline en une seule exécution :
- Regex patterns : `r'/content/prestation/[^/]+/[a-z].*?-\d{4,5}'`
- Gère les deux formats (URL complète et lien markdown)
- Met à jour les compteurs automatiquement
- Affiche un résumé complet

Usage :
```bash
python scripts/cleanup_city_links.py
```

## Intégration Vault

Après exécution :
1. Rapport dans `projects/theo-seo/articles/city-cleanup-report-YYYY-MM-DD.md`
2. Mettre à jour `wiki/log.md`
3. Ajouter dans `raw/daily/YYYY-MM-DD.md`

## Intégration Pipeline SEO

Ce skill doit être exécuté **automatiquement après chaque deep scan**. Ajouter comme étape 8 du pipeline SEO Deep Scan v2.0 :

```
Étape 7: Exécution summary
Étape 8: City cleanup (seo-orphaned-city-cleanup) ← NOUVEAU
```

## Stats de référence (13 avril 2026)

| Métrique | Pass 1 (prestation) | Pass 2 (trade) | Total |
|----------|---------------------|-----------------|-------|
| Fichiers scannés | 1,035 | 1,035 | 1,035 |
| Fichiers modifiés | 160 | 17 | 177 |
| Liens supprimés | 1,635 | 319 | **1,954** |
| Villes trouvées | 52 | 49 | 52 |
| Liens restants | 0 | 0 | **0** |
