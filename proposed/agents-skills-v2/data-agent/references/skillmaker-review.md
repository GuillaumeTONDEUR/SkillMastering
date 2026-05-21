# SkillMaker Review - diane-data

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 41/100
- Original status: blocked
- Findings: P0=1, P1=5, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P1 `name-dir-mismatch`**: `name` (diane-data) does not match directory (data-agent). Correction: Rename the folder or update frontmatter.
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_ab_test_interpreter, recommended_model_metabase_queries, recommended_model_unit_eco_modeling, token_budget_target, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `long-without-disclosure`**: Long SKILL.md without references directory. Correction: Split examples, schemas, and deep reference material out of the main file.
- **P0 `broken-reference`**: Referenced file does not exist: ../00-business-unit-framework.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.
- **P1 `absolute-personal-path`**: Personal absolute path detected. Correction: Use relative paths from the skill root or placeholders.

## Migrated Non-Standard Frontmatter

```json
{
  "display_name": "📊 Diane (Data)",
  "aliases": "[data-agent, data-chief]",
  "type": "growth-agent",
  "version": "1.0",
  "created": "2026-04-17",
  "owner": "Pierre",
  "parent_orchestrator": "pierre (#25)",
  "protocol": "needhelp-skills/growth-team/00-growth-protocol.md",
  "domain": "Data & Analytics (dashboards, queries, unit economics, A/B tests, cohorts)",
  "recommended_model": "sonnet-4-6  # Synthèse data post-digest ETL (Phase 2 plan token-optim 30/04). Hypothèses, lecture critique chiffres.",
  "recommended_model_unit_eco_modeling": "opus-4-7  # #20 unit economics + #22 pricing = modélisation stratégique",
  "recommended_model_ab_test_interpreter": "opus-4-7  # #21 = significance + recommandation décision = vraie valeur",
  "recommended_model_metabase_queries": "haiku-4-5  # #33 = écriture SQL templated, Haiku ok",
  "token_budget_target": "≤4k tokens/run quotidien post-Phase 2 ETL"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
