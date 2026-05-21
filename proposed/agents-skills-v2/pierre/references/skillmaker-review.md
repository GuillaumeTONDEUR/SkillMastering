# SkillMaker Review - pierre

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 49/100
- Original status: blocked
- Findings: P0=16, P1=3, P2=3

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: created, manages, mode_q2_2026, mode_q3_2026, owner, peers_l2, recommended_model, recommended_model_gates, replaces, reports_to, token_budget_target, type, updated, version, write_zone. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `long-without-disclosure`**: Long SKILL.md without references directory. Correction: Split examples, schemas, and deep reference material out of the main file.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/INDEX.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/01-adele-ads/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/02-theo-seo/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/03-camille-crm/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/04-lola-social/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/05-bruno-marketplace/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/06-diane-data/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../64-victor-conversion/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../64-victor-conversion/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/00-growth-protocol.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../adwords/briefs/2026-04-22_brief-ads.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../adwords/briefs/2026-04-21_brief-ads.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../outputs/marketplace-agent/reputation-2026-04-22.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../outputs/marketplace-agent/reputation-2026-04-21.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: chemin relatif depuis le brief Pierre Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../growth-team/00-growth-protocol.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "growth-portfolio-gatekeeper",
  "version": "2.0",
  "created": "2026-04-17",
  "updated": "2026-05-20",
  "owner": "Guillaume (GT)",
  "manages": "[adele-ads, theo-seo, camille-crm, lola-social, bruno-marketplace, diane-data, victor-conversion (#64)]",
  "reports_to": "Jean (#00 MoM)",
  "peers_l2": "[michel (#48), jacqueline (#57)]",
  "mode_q2_2026": "portfolio gatekeeper transition (Jean-facing, no routine daily dispatch)",
  "mode_q3_2026": "strategist gate-keeper (3 gates trimestrielles + decision packs Jean-facing)",
  "replaces": "25-growth-orchestrator (archivé vers _archive/skills/)",
  "write_zone": "projects/pierre-strategy/",
  "recommended_model": "sonnet-4-6  # Portfolio gate, collisions, blockers, decision packs. Opus uniquement pour gates trimestrielles strategist Q3 (publication stratégique, retro)",
  "recommended_model_gates": "opus-4-7  # 3 gates Q3 (Roadmap / Publication / Retro) = vraie valeur LLM stratégique",
  "token_budget_target": "≤2.5k tokens/portfolio gate"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
