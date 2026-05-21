# SkillMaker Review - sophie

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 44/100
- Original status: blocked
- Findings: P0=14, P1=3, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: created, hierarchy_role, last_updated, learnings_path, level, owner, peer_l1, recommended_model, recommended_model_cleanup, reports_to, token_budget_target, type, version, write_zone. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `skill-md-too-long`**: Body has 913 lines. Correction: Move detail into focused files under `references/`.
- **P2 `generic-filler`**: Generic filler detected: best practices. Correction: Replace generic advice with concrete project-specific procedure.
- **P0 `broken-reference`**: Referenced file does not exist: orchestrators/sophie-input/reminders/{file}.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/00-business-unit-framework.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../2026-04-21.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: raw/outputs/sophie/signals/2026-04-22_0745_signals.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: raw/outputs/bruce/2026-04-22.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: raw/outputs/sophie/signals/2026-04-21_1900_signals.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: raw/outputs/sophie/signals/2026-04-22_0745_signals.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: orchestrators/sophie-input/briefs/2026-04-22_to-pierre_cvr-drop.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../2026-04-22.md#bing-investigation Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../2026-04-19.md#sanity-cdn Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: wiki/synthesis/autonomy-roadmap-p13-q2-q3-2026.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../projects/lola-social/PROCESS-CANVA-BULK.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: 2026-04-27_sophie-cleanup.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/00-business-unit-framework.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "input-intelligence",
  "version": "2.1",
  "created": "2026-04-17",
  "last_updated": "2026-05-07",
  "owner": "Guillaume (GT)",
  "level": "L1   # 🆕 v2.0 : niveau 1 avec Jean (les 2 portes d'entrée GT)",
  "reports_to": "GT (directement, mais peut aussi brief Jean)",
  "peer_l1": "jean (#00)",
  "write_zone": "orchestrators/sophie-input/",
  "hierarchy_role": "input intelligence (Jean = dispatch synchrone, Sophie = scan asynchrone proactif)",
  "learnings_path": "learnings/index.md  # 🆕 POC pattern \"skills apprenants\" Vague 3+ — Sophie cobaye 28/04",
  "recommended_model": "sonnet-4-6  # Sonnet pour classification signaux + nuance arbitrage. Haiku pour cleanup formatage.",
  "recommended_model_cleanup": "haiku-4-5  # Mode cleanup (capacité 9 reformat daily) = formatage déterministe",
  "token_budget_target": "≤4k tokens/run (vs ~6k baseline avant optim 30/04)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
