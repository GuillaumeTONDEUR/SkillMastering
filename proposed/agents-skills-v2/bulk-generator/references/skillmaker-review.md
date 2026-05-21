# SkillMaker Review - bulk-generator

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 42/100
- Original status: blocked
- Findings: P0=1, P1=1, P2=3

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P0 `missing-description`**: Frontmatter is missing `description`. Correction: Describe what the skill does and when to use it.
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: callable_by, created, depends_on, purpose, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "execution-primitive",
  "version": "1.0",
  "created": "2026-04-17",
  "purpose": "Primitive transverse pour transformer 1 template + 1 jeu de données (CSV, XLSX, JSON) en N outputs. Exemples : 200 visuels Canva color-coded par catégorie de service, 50 pages Sanity ville × service, 30 variantes d'annonces RSA, 10 versions d'email personnalisées par segment. Appelée par les agents growth pour automatiser la production à échelle.",
  "callable_by": "Tous les agents growth",
  "depends_on": "- platform-publisher (#66) — pour pousser les outputs générés\n- MCPs plateformes (canva, sanity, notion) — selon cible"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
