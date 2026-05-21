# SkillMaker Review - morning-workflow

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 48/100
- Original status: revise
- Findings: P0=0, P1=3, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: created, display_name, estimated_duration, mode, output_format, owner, runs_log_dir, trigger, trigger_path_bat, type, version, wiki_citations_obligatoires. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `no-validation-loop`**: No validation or verification loop detected. Correction: Add a `Validation Gate` section before final output.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "display_name": "🌅 Morning workflow",
  "type": "meta-orchestrator",
  "version": "1.0",
  "created": "2026-04-27",
  "trigger": "/morning-workflow",
  "trigger_path_bat": "D:\\Codex\\scripts\\morning.bat",
  "owner": "Guillaume (GT)",
  "mode": "session-vivante (pas sub-process)",
  "runs_log_dir": "orchestrators/sophie-input/morning-runs/",
  "output_format": "1 fichier MD par étape + récap consolidé",
  "estimated_duration": "5-10 minutes (vs 5-7 min d'overhead bootstrap par étape en sub-process)",
  "wiki_citations_obligatoires": "true (BRIDGE rule)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
