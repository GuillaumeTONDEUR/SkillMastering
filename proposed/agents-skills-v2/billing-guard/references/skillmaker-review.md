# SkillMaker Review - billing-guard

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 37/100
- Original status: blocked
- Findings: P0=1, P1=2, P2=3

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P0 `missing-description`**: Frontmatter is missing `description`. Correction: Describe what the skill does and when to use it.
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: cadence, created, number, parent, protocol, tier_max, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `no-validation-loop`**: No validation or verification loop detected. Correction: Add a `Validation Gate` section before final output.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "pureplayer-agent",
  "number": "03",
  "version": "1.0",
  "created": "2026-04-21",
  "parent": "jacqueline (#57)",
  "protocol": "needhelp-skills/pureplayer-team/00-pureplayer-protocol.md",
  "cadence": "hebdomadaire (lundi 8h30) + à la demande",
  "tier_max": "1  # analyse Tier 0 + append daily note Tier 1"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
