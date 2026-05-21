# SkillMaker Review - seo-orphaned-city-cleanup

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 52/100
- Original status: blocked
- Findings: P0=2, P1=2, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P0 `broken-reference`**: Referenced file does not exist: /content/prestation/... Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: /content/prestation/[service]/[ville]-[codepostal] Correction: Create the file or fix the relative link.
- **P2 `script-no-cli-help`**: Python script lacks obvious CLI/help interface: cleanup_city_links.py Correction: Add argparse with useful errors and examples.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
