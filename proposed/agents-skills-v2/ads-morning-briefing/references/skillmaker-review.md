# SkillMaker Review - ads-morning-briefing

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 46/100
- Original status: blocked
- Findings: P0=6, P1=3, P2=3

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: deprecated_date, deprecated_reason, status. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `no-validation-loop`**: No validation or verification loop detected. Correction: Add a `Validation Gate` section before final output.
- **P0 `broken-reference`**: Referenced file does not exist: ../../projects/michel-system/submissions/2026-04-28_p12-1-wiki-integration-healthcheck.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/concepts/ads/google-ads-needhelp-strategy.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/entities/tools/google-ads.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/synthesis/MASTER_ROADMAP-DAILY.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/synthesis/growth-3-0-roadmap-q2-2026.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/entities/competitors/yoojo.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.

## Migrated Non-Standard Frontmatter

```json
{
  "status": "deprecated",
  "deprecated_date": "2026-04-29",
  "deprecated_reason": "GT no-Notion policy + redondance avec adele-ads-morning"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
