# SkillMaker Review - cron-doctor

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 41/100
- Original status: blocked
- Findings: P0=1, P1=4, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: archived_on, archived_reason, created, owner, parent_orchestrator, protocol, status, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `long-without-disclosure`**: Long SKILL.md without references directory. Correction: Split examples, schemas, and deep reference material out of the main file.
- **P0 `broken-reference`**: Referenced file does not exist: ../00-agent-protocol.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.
- **P1 `absolute-personal-path`**: Personal absolute path detected. Correction: Use relative paths from the skill root or placeholders.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "michel-agent",
  "version": "1.0",
  "created": "2026-04-17",
  "owner": "Michel",
  "parent_orchestrator": "michel (#48)",
  "protocol": "needhelp-skills/michel-team/00-agent-protocol.md",
  "status": "archived",
  "archived_on": "2026-04-28",
  "archived_reason": "Pas d'usage actuel — décision GT 2026-04-27 (audit agents). Réactivable si besoin debug scheduler."
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
