# SkillMaker Review - adele-ads

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 47/100
- Original status: blocked
- Findings: P0=2, P1=3, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P1 `name-dir-mismatch`**: `name` (adele-ads) does not match directory (ads-agent). Correction: Rename the folder or update frontmatter.
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_deep_dive, token_budget_target, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P0 `broken-reference`**: Referenced file does not exist: ../00-growth-protocol.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../00-business-unit-framework.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "display_name": "📢 Adèle (Ads)",
  "aliases": "[ads-agent, ads-chief]",
  "type": "growth-agent",
  "version": "1.0",
  "created": "2026-04-17",
  "owner": "Pierre",
  "parent_orchestrator": "pierre (#25)",
  "protocol": "needhelp-skills/growth-team/00-growth-protocol.md",
  "domain": "Ads (Google Ads, Facebook Ads, Bing Ads)",
  "recommended_model": "sonnet-4-6  # Reco contextuelle nuancée post-digest ETL (Phase 1 plan token-optim 30/04). Opus pour deep-dives stratégiques mensuels uniquement.",
  "recommended_model_deep_dive": "opus-4-7  # Audits stratégiques (ex deep-dive S2-W14-W17 du 29/04) = vraie analyse multi-dim",
  "token_budget_target": "≤3k tokens/run quotidien post-Phase 1 ETL (vs ~15k baseline avant optim)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
