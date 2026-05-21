# SkillMaker Review - insights-miner

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 41/100
- Original status: blocked
- Findings: P0=2, P1=2, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: created, cron, new_scope_2026-04-28, owner, parent_orchestrator, protocol, status, type, unarchived_extends_scope, unarchived_on, unarchived_reason, updated, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P0 `broken-reference`**: Referenced file does not exist: ../00-agent-protocol.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../growth-team/00-growth-protocol.md#142-monthly-retrospective-1er-du-mois Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "michel-agent",
  "version": "1.1",
  "created": "2026-04-17",
  "updated": "2026-04-28",
  "owner": "Michel",
  "parent_orchestrator": "michel (#48)",
  "protocol": "needhelp-skills/michel-team/00-agent-protocol.md",
  "status": "active",
  "unarchived_on": "2026-04-28",
  "unarchived_reason": "Re-activé pour Pattern POC \"skills apprenants\" Vague 3+ plan vault audit\n(`ok-en-gros-je-elegant-hopcroft.md`). Nouveau scope : agréger les learnings\nextraits dans chaque `needhelp-skills/[skill]/learnings/index.md` pour identifier\npatterns récurrents → proposer updates SKILL.md à Michel pour validation GT.\nAncien scope (skills usage / blind spots) maintenu en parallèle.",
  "unarchived_extends_scope": "true",
  "new_scope_2026-04-28": "skill-learnings-aggregation",
  "cron": "insights-miner-monthly (1er du mois 9h)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
