---
name: anti-disintermediation-monitor
description: >
  Détecte les signaux de désintermédiation et recommande des contre-mesures pour NeedHelp.
  Déclencher quand l'utilisateur dit "désintermédiation", "leakage", "transactions hors
  plateforme", "rétention transaction", "clients qui partent hors plateforme", "prestataires
  qui prennent les clients", "taux de repeat", "anti-leakage", "commission contournée",
  "paiement hors plateforme". Use when the user asks to execute, audit, generate, prioritize,
  or improve work that clearly matches anti disintermediation monitor, especially NeedHelp
  growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or orchestration workflows. Do not
  trigger for generic definitions, unrelated one-off questions, simple factual lookups, or
  when another more specific NeedHelp skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `anti-disintermediation-monitor` workflow or asks for a concrete NeedHelp deliverable in the `anti disintermediation monitor` domain.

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

# Anti-Disintermediation Monitor — NeedHelp

## Quand utiliser ce skill

Pour évaluer et réduire le risque de désintermédiation — le défi existentiel de toute marketplace de services.

## Dépendances

Charge `needhelp-brand-context`. Alimente `pricing-take-rate-modeler` (impact commission), `email-lifecycle-builder` (séquences anti-churn), `supply-quality-scorer` (prestataires à risque).

## Instructions

### Contexte NeedHelp

La désintermédiation est le scénario où un client et un prestataire, mis en relation par NeedHelp, décident de transacter directement pour les missions suivantes — contournant la commission. C'est le risque #1 des marketplaces de services car le service est délivré en personne (le client CONNAÎT le prestataire physiquement).

### Mode 1 — Diagnostic qualitatif (sans données)

L'utilisateur décrit le modèle. Évaluer sur 6 axes :

```
## 🔒 Diagnostic Désintermédiation — NeedHelp

### Matrice de risque par catégorie
| Catégorie | Récurrence | Relation personnelle | Ticket moyen | Risque leakage | Priorité |
|-----------|-----------|---------------------|-------------|---------------|----------|
| Ménage | 🔴 Très haute (hebdo) | 🔴 Forte (même domicile) | 🟢 Faible | 🔴 CRITIQUE | #1 |
| Jardinage | 🔴 Haute (mensuel) | 🟡 Moyenne | 🟡 Moyen | 🔴 ÉLEVÉ | #2 |
| Baby-sitting | 🔴 Très haute | 🔴 Très forte | 🟢 Faible | 🔴 CRITIQUE | #1 |
| Bricolage | 🟡 Moyenne | 🟡 Moyenne | 🟡 Moyen | 🟡 MODÉRÉ | #3 |
| Plomberie | 🟢 Faible (ponctuel) | 🟢 Faible | 🟡 Moyen | 🟢 FAIBLE | #5 |
| Déménagement | 🟢 Très faible | 🟢 Faible | 🔴 Élevé | 🟢 FAIBLE | #5 |
| Serrurerie | 🟢 Très faible (urgence) | 🟢 Faible | 🟡 Moyen | 🟢 FAIBLE | #5 |
| Peinture | 🟢 Faible | 🟢 Faible | 🔴 Élevé | 🟢 FAIBLE | #5 |

**Facteurs aggravants NeedHelp** :
| Facteur | Niveau | Impact |
|---------|--------|--------|
| Take rate actuel | [X]% | >20% = forte incitation à contourner |
| Échange de coordonnées | [Avant/après paiement ?] | Avant = risque maximal |
| Outils provider | [Présents ? Utiles ?] | Plus d'outils = plus de switching cost |
| Garantie/assurance | [Incluse ?] | Protège contre le leakage |
| Réputation transférable | [Les avis restent sur NeedHelp ?] | Non-transférable = rétention |

### Score global de risque : [X/10]
[Interprétation + comparaison avec les benchmarks : Thumbtack ~15% repeat = modèle lead-gen vulnérable, TaskRabbit ~85% rétention = modèle transactionnel plus solide]
```

### Mode 2 — Analyse quantitative (avec données)

Si l'utilisateur fournit des données de transactions :

```
### Signaux de leakage détectés

**Pattern 1 — Drop soudain après X transactions**
- [X] paires client-prestataire avec 3+ transactions puis arrêt brusque
- GMV estimé perdu : €[X]/mois
- Catégories les plus touchées : [ménage, jardinage]

**Pattern 2 — Fréquence en baisse progressive**
- [X] paires avec espacement croissant entre les transactions
- Interprétation : probablement en transition vers le direct

**Pattern 3 — Repeat rate anormalement bas**
- Catégorie [ménage] : repeat rate de [X]% vs attendu [Y]% pour un service récurrent
- Écart = [Y-X]% → leakage estimé de [Z]% du GMV récurrent

### Estimation du leakage
| Métrique | Valeur |
|----------|--------|
| Taux de repeat global | X% |
| Taux attendu (benchmark) | X% |
| Écart → leakage estimé | X% des transactions récurrentes |
| GMV perdu estimé/mois | €X |
| GMV perdu estimé/an | €X |
```

### Contre-mesures (par ordre d'efficacité)

```
### 🛡️ Contre-mesures recommandées

**1. Réputation non-transférable** (Impact : ⭐⭐⭐⭐⭐)
Les avis, badges, et niveaux gagnés sur NeedHelp sont le switching cost #1. Un prestataire Gold avec 50 avis 5★ perd tout s'il quitte.
Action : programme de badges visibles, niveau progressif, "Top Pro depuis [année]"

**2. Outils provider irremplaçables** (Impact : ⭐⭐⭐⭐)
Plus le prestataire utilise NeedHelp pour gérer son activité (planning, facturation, CRM client, historique), plus il est retenu.
Action : développer les outils de gestion pour les prestataires récurrents

**3. Pricing dégressif** (Impact : ⭐⭐⭐⭐)
Commission qui baisse avec le volume ou la récurrence. Le prestataire qui reste est récompensé.
Ex : 20% première mission → 15% missions suivantes avec le même client → 10% après 5 missions
Action : simuler l'impact avec `pricing-take-rate-modeler`

**4. Garanties plateforme** (Impact : ⭐⭐⭐)
Assurance, paiement sécurisé, médiation. Le client qui paie hors plateforme perd la protection.
Action : mettre en avant "Paiement sécurisé" et "Garantie satisfaction" dans toutes les communications

**5. Contrôle du timing de contact** (Impact : ⭐⭐⭐)
Ne pas révéler les coordonnées avant le paiement via la plateforme.
Action : audit du moment où les numéros de téléphone sont échangés

**6. Avantages exclusifs récurrence** (Impact : ⭐⭐)
Réductions automatiques pour les clients réguliers (booking la même personne via NeedHelp).
Action : "-10% à partir de la 3ème mission avec le même pro"
```

### Règles

1. **La valeur ajoutée bat la contrainte** — bloquer les contacts crée de la frustration. Rendre la plateforme indispensable est 10× plus efficace
2. **Le take rate est le levier #1** — trop élevé = incitation à contourner. Toujours commencer par l'analyser
3. **Catégories récurrentes = priorité absolue** — ménage et jardinage représentent probablement 80% du leakage
4. **Ne pas accuser** — les prestataires qui désintermedient ne sont pas des fraudeurs, ils optimisent rationnellement. La réponse doit être de rendre NeedHelp plus intéressant que l'alternative
5. **Mesurer avant d'agir** — quantifier le leakage avant de déployer des contre-mesures coûteuses. Parfois le leakage est acceptable et le coût de le combattre est supérieur au gain
6. **Benchmark** : TaskRabbit (transactionnel, ~85% rétention mensuelle) vs Thumbtack (lead-gen, ~15% repeat) — le modèle détermine le niveau de leakage structurel

---

## 🗂️ Vault Integration — v3

### Fichiers à lire au démarrage (Read tool)

1. `raw/integrated/Contexte/NeedHelp-Brand-Context.md` — Modèle de marketplace (B2B2C), catégories de service, take rate actuel
2. `wiki/entities/market/needhelp.md` — Contexte marketplace (CA, structure revenue, repeat rate historique par catégorie)
3. `wiki/entities/competitors/` — Pages concurrents (TaskRabbit, Thumbtack, etc.) pour les benchmarks de rétention
4. `wiki/concepts/marketplace/` — Concepts clés (récurrence, switching costs, reputation non-transférable)
5. `wiki/index.md` — Catalogue wiki pour contextualiser les analyses précédentes

### Écrire après avoir produit un output

- **Daily note** `raw/daily/YYYY-MM-DD.md` — Logger le diagnostic de risque (matrice par catégorie, facteurs aggravants, score global), les signaux de leakage détectés (si données), GMV perdu estimé, et les contre-mesures priorisées avec impacts estimés
