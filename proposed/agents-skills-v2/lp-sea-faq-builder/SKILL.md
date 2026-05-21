---
name: lp-sea-faq-builder
description: >
  Sous-skill de #70 lp-sea-bulk-duplicator. Génère 10 Q/A axées SEA (objection levée +
  déclencheur action immédiate, pas FAQ informationnelle SEO long). Format JSON Sanity-ready
  pour injection dans la section `faq` du template LP SEA. Déclencher quand orchestrateur #70
  demande un bloc FAQ, ou quand GT dit "génère FAQ pour LP [service]", "10 questions LP SEA".
  Use when the user asks to execute, audit, generate, prioritize, or improve work that clearly
  matches lp sea faq builder, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace,
  social, Sanity, or orchestration workflows. Do not trigger for generic definitions,
  unrelated one-off questions, simple factual lookups, or when another more specific NeedHelp
  skill owns the task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `lp-sea-faq-builder` workflow or asks for a concrete NeedHelp deliverable in the `lp sea faq builder` domain.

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

# ❓ LP SEA FAQ Builder — Skill #72

> Sous-skill de #70. Produit 10 Q/A pour la section FAQ d'une LP SEA. **Différent du SEO long** : axé conversion immédiate, pas information.

---

## Différence vs FAQ SEO classique (#36 seo-qat-writer)

| Critère | FAQ SEO (skill #36) | FAQ SEA (ce skill #72) |
|---|---|---|
| Longueur réponse | 100-300 mots | **40-80 mots max** |
| Ton | Informationnel, pédagogique | **Action, rassurant, immédiat** |
| Volume | 10+ Q/A profondes | **Exactement 10 Q/A courtes** |
| Objectif | Ranking SEO + featured snippet | **Lever objections + déclencher devis** |
| Format Sanity | `block` rich text + headings | `columns` simple Q/A |
| CTA dans réponses | Optionnel | **Recommandé** (1 CTA tous les 3-4 Q/A) |

---

## Les 10 catégories obligatoires (cadre éditorial)

Chaque LP SEA doit couvrir ces 10 angles dans cet ordre — adaptés au service :

1. **Prix / "Combien ça coûte ?"** → renvoie à fourchette + CTA devis
2. **Délai d'intervention / "En combien de temps ?"** → 24-48h NeedHelp
3. **Qualifications du pro / "Comment vérifiez-vous les pros ?"** → vérification + assurance AXA
4. **Garantie / "Que se passe-t-il si je ne suis pas satisfait ?"** → satisfaction garantie + remboursement
5. **Zone géographique / "Vous intervenez dans ma ville ?"** → couverture France entière
6. **Modalités paiement / "Comment je paie ?"** → paiement après intervention validée
7. **Devis / "Le devis est gratuit ?"** → oui + sans engagement + délai 1h
8. **Spécificité du service** (variable selon le service) → ex pose cuisine : "Vous démontez l'ancienne ?"
9. **Matériel fourni / "Dois-je fournir l'outillage ?"** → précisions service-spécifique
10. **Annulation / "Je peux annuler ?"** → conditions souples NeedHelp

---

## Input attendu

```json
{
  "service_slug": "kitchen-installation",
  "keyword": "pose cuisine ikea",
  "persona": "propriétaire pressé",
  "prix_depart": 150,
  "tableau_prix_resume": "Pose cuisine 2m: 150€ / Cuisine en L: 250€ / Îlot central: 400€"
}
```

---

## Pipeline

1. Charger contexte NeedHelp brand (#01) pour TOV
2. Pour chaque des 10 catégories : générer 1 Q + 1 R adaptée au service
3. Vérifier toutes réponses ≤ 80 mots
4. Vérifier 2-3 CTA cliquables intégrés (lien vers `/post-job/...`)
5. Format JSON Sanity `columns` block

---

## Output attendu

```json
{
  "faq_count": 10,
  "sanity_block_json": {
    "_type": "columns",
    "columns": [
      {
        "_type": "contentBlock",
        "_key": "<random-12-hex>",
        "content": [
          { "_type": "block", "style": "h3", "children": [{"_type": "span", "text": "Combien coûte la pose d'une cuisine IKEA ?"}] },
          { "_type": "block", "style": "normal", "children": [{"_type": "span", "text": "Le tarif dépend de la taille et de la complexité..."}] }
        ]
      }
      // ... 9 autres
    ]
  },
  "categories_couvertes": ["prix", "delai", "qualif", "garantie", "zone", "paiement", "devis", "specifique", "materiel", "annulation"]
}
```

---

## 🗂️ Vault Integration

### À lire
- `raw/integrated/Contexte/NeedHelp-Brand-Context.md` (TOV obligatoire)
- `D:\Codex\needhelp-skills\70-lp-sea-bulk-duplicator\fixtures\prestation-mapping-canonical.csv` (matching service_slug pour image alt + descriptions)

### À écrire
- Rien d'autonome — output retourné à l'orchestrateur #70

---

## Garde-fous

1. **Exactement 10 Q/A** — pas 8, pas 12. C'est le cadre éditorial NeedHelp validé.
2. **Réponses ≤ 80 mots** — sinon convertit en sous-bullets.
3. **CTA dans 2-3 réponses minimum** : lien vers `/post-job/<service-slug>` ou bouton devis.
4. **Pas de mention concurrence** dans les réponses.
5. **Toujours mentionner Trustpilot ou note moyenne** dans 1-2 Q/A (signal de réassurance).
6. **Ton TOV NeedHelp** : direct, simple, sans jargon, "vous" pas "tu".
