# Structure v8 — Template canonique SEO NeedHelp (2026-04-22)

> Structure CANONIQUE validée GREEN par GT le 22/04/2026. Tout MD produit par `seo-qat-writer` DOIT suivre ce pattern pour que le build Sanity (`sanity-page-build` #44) sorte au format final accepté.

**Référence de build** : `D:\Claude\raw\outputs\seo-agent\scripts\build_sanity_v8.py` (gold standard).

---

## 🔴 11 règles v8 absolues

### R1. Title
- Format : `# [Titre SEO de l'article]` (H1 unique)
- NE JAMAIS mettre de marqueur version/draft dans le title doc Sanity (`FR [TOPIC] [SUBJECT] [YEAR]`)
- Exemple : `FR PRIX Rénovation Salle de Bain 2026` ✅ ; `FR PRIX ... (v8 fix)` ❌

### R2. Breadcrumb (géré par build — ne pas inclure dans le MD)
- `Article > [TC_LABEL] > [Titre article]` (sans "Accueil")
- 2 internalLinks : Article route (`2dd6e29c-...`) + TC route (cf routes-mapping.md)

### R3. `section.title` NATIF
- Sanity a un champ `title` sur `section` → utiliser
- Ne PAS mettre de `## H2` dans le premier bloc du contentBlock (doublon)

### R4. Sauts de ligne entre tableaux
- Si 2 tableaux consécutifs : bloc texte intermédiaire avec lignes vides avant ET après

### R5. Listes > 4 sous-items = split 2 colonnes
- Section avec 6+ H3 : split en `columns size: 2` (moitié gauche / moitié droite)

### R6. CTA `button_outlined` après Résumé express
- Obligatoire juste après le résumé
- `type: button_outlined` + route devis du TC
- Titre : `"Demander un devis pour la [rénovation|installation|pose]"` selon thème

### R7. Pas de section "Passez à l'action"
- Redondante avec `strategies`, NE PAS l'écrire

### R8. Pas de section "en-bref" table
- Si résumé express présent, ne PAS faire de table "chiffres clés" (doublon)

### R9. Auteur raccourci
- `Auteur : Guillaume T - NeedHelp.` (et rien de plus)

### R10. Sources = URLs profondes
- Jamais homepages (capeb.fr, ffbatiment.fr) → toujours pages spécifiques
- Minimum 7 sources avec externalLink markDefs

### R11. Photos filter STRICT par thème
- 4 images minimum, toutes liées au thème de l'article
- Jamais d'image hors-sujet

---

## 📋 Structure canonique MD (13 sections)

```markdown
---
date: YYYY-MM-DD
type: prix|info|comment|transac|blog
slug: /content/[slug]
mot_cle_principal: [keyword]

# Injection auto par seo-qat-writer (voir routes-mapping.md)
tc_slug: [bathroom|kitchen|plumbing-heating|...]
tc_label: [Salle de Bains|Cuisine|...]
tc_route_ref: [_id du TC]
devis_route_ref: [_id de la route Funnel adaptée]
devis_posting_url: [/posting/xxx/start]
devis_cta_title: "Demander un devis pour la [action]"

# Autres champs standards
hub: https://www.needhelp.com/content/[tc]
confidence: [high|medium|low]
---

# [Titre public de l'article]

[Intro de 2-3 paragraphes posant le problème + chiffres clés annoncés]

---

## 📌 Résumé express : chiffres clés [sujet] [année]

**6-7 bullets avec 1 chiffre STRONG par bullet** (pour GEO) :

- [Contexte]: **[chiffre clé]** [suite].
- [Contexte]: **[chiffre clé]** [suite].
- [...]

> CTA button_outlined sera injecté automatiquement par le build après ce résumé.

---

## Tableau synthétique : [prix|caractéristiques|etc]

[Tableau 1]
| Colonne | Colonne | Colonne | Colonne |
|---------|---------|---------|---------|
| ... | ... | ... | ... |

*[Texte intermédiaire]* ← avec sauts de ligne gérés auto par le build

[Tableau 2]
| ... |

---

## [H2 équivalent "Décortiquer le prix" ou "Postes"]

[Intro]

### 1. [Sous-poste 1]
[Paragraphes]

### 2. [Sous-poste 2]
[Paragraphes]

[... jusqu'à 6 sous-postes max si possible → déclenche split 2-col]

---

## Les facteurs qui font varier [le prix|la difficulté]

### [Facteur 1]
[Paragraphes]

### [Facteur 2]
[Bullet points si liste]
- Point 1
- Point 2

---

## Tendances [année] : ce qui influence

### [Tendance 1]
[Paragraphe]

### [Tendance 2]
[Paragraphe]

---

## TVA et aides : optimiser son budget

### TVA réduite à 10 %
[Conditions + économie]

### MaPrimeRénov' / MaPrimeAdapt'
- [Aide 1]
- [Aide 2]

### Éco-PTZ
[Montant + conditions]

### Crédit d'impôt adaptation PMR
[Plafond + conditions]

---

## Lire et comparer un devis

### Mentions obligatoires (DGCCRF)
[Paragraphe résumant les mentions]

### Pièges à repérer
> [Blockquote des signaux d'alerte]

### Comparer 3 devis
[Méthode]

---

## [N] stratégies pour optimiser votre budget

- Stratégie 1
- Stratégie 2
- [... jusqu'à 7 bullets]

---

## FAQ : questions fréquentes sur [sujet]

### Question 1 ?
> Réponse 1 (blockquote).

### Question 2 ?
> Réponse 2.

[... 10 Q/A minimum pour GEO]

---

## Sources & Références

7 sources OBLIGATOIRES avec URLs profondes (en externalLink) :

- CAPEB — [titre spécifique](https://www.capeb.fr/[path-specifique])
- FFB — [titre spécifique](https://www.ffbatiment.fr/[path-specifique])
- Service-Public.fr — [titre spécifique](https://www.service-public.fr/[path-specifique])
- Légifrance — [article spécifique](https://www.legifrance.gouv.fr/[path])
- ANAH — [page spécifique](https://www.anah.gouv.fr/[path])
- DGCCRF — [page spécifique](https://www.economie.gouv.fr/dgccrf/[path])
- AFNOR — [norme spécifique](https://www.afnor.org/[path])

**À propos de cet article**

Auteur : Guillaume T - NeedHelp.
Date de publication : [DD mois YYYY] — Dernière mise à jour : [DD mois YYYY].

> [Disclaimer final : variabilité des prix, recommander 3-4 devis]
```

---

## 🚫 À NE PAS GÉNÉRER (sections supprimées v8)

- **Section "Passez à l'action" / CTA final** → supprimée (redondante avec strategies)
- **Section "en-bref" table des chiffres clés** → supprimée si résumé express présent

---

## ✅ Sections bonus (si budget éditorial)

- **Section "photos"** : sera auto-générée par le build avec 4 tiles (pas à écrire dans MD)
- **Section "projet" (4 étapes + CTA)** : auto-générée par build
- **Section "autres-articles" / "villes"** (common block) : à ajouter si pertinent

---

## 🎯 Checklist avant SUBMIT

- [ ] Frontmatter avec `tc_slug`, `tc_route_ref`, `devis_route_ref`, `devis_posting_url`
- [ ] Résumé express avec 6-7 bullets (1 strong par bullet)
- [ ] 13 sections canoniques dans l'ordre ci-dessus
- [ ] FAQ ≥ 10 Q/A
- [ ] 7 sources avec URLs profondes (pas homepages)
- [ ] Auteur raccourci "Guillaume T - NeedHelp"
- [ ] Pas de section "Passez à l'action"
- [ ] Pas de section "en-bref" table (doublon résumé)

---

*Structure v8 — validée GREEN GT 2026-04-22 sur `prix-renovation-salle-de-bain-2026-v8` (draft `drafts.fdaa865f-e18d-46fa-a24a-fab26250bdc2`)*
