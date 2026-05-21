# SkillMaker Review - export-bridge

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
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: callable_by, created, produces, purpose, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "execution-primitive",
  "version": "1.0",
  "created": "2026-04-17",
  "purpose": "Primitive pour produire des fichiers d'import structurés pour toutes les plateformes externes (Google Ads Editor, Meta Ads Bulk, Sanity batch, Braze import, Stripe CSV, Search Console sitemaps, etc.). Complémentaire de platform-publisher : quand le MCP n'existe pas ou est cassé, export-bridge produit le fichier que GT ou l'équipe tech importe manuellement.",
  "callable_by": "Tous les agents growth",
  "produces": "fichiers CSV / XLSX / JSON / XML dans raw/outputs/{platform}-import/"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
