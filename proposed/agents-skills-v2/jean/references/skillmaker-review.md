# SkillMaker Review - jean

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 45/100
- Original status: blocked
- Findings: P0=8, P1=3, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: created, level, manages, owner, peer_l1, recommended_model, recommended_model_dispatch_simple, reports_to, token_budget_target, type, updated, version, write_zone. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `long-without-disclosure`**: Long SKILL.md without references directory. Correction: Split examples, schemas, and deep reference material out of the main file.
- **P0 `broken-reference`**: Referenced file does not exist: ../adwords/briefs/2026-04-22_brief-ads.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../outputs/pierre/daily-brief-2026-04-22.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../adwords/briefs/2026-04-21_brief-ads.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../outputs/marketplace-agent/reputation-2026-04-22.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../outputs/pierre/daily-brief-2026-04-22.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: chemin relatif depuis raw/daily/ Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../projects/michel-system/submissions/2026-04-28_p12-1-wiki-integration-healthcheck.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/synthesis/page.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "meta-manager",
  "version": "2.0",
  "created": "2026-04-17",
  "updated": "2026-04-24",
  "owner": "Guillaume (GT)",
  "level": "L1   # 🆕 v2.0 : avec Sophie, au-dessus de 10 peers L2",
  "reports_to": "GT",
  "manages": "[michel (#48), pierre (#25), jacqueline (#57), adele-ads, theo-seo, camille-crm, lola-social, bruno-marketplace, diane-data, victor-conversion (#64)]",
  "peer_l1": "sophie (#00)",
  "write_zone": "orchestrators/jean-mom/",
  "recommended_model": "opus-4-7  # Vraie synthèse cross-agent stratégique + arbitrage Tier 2. Garder Opus.",
  "recommended_model_dispatch_simple": "sonnet-4-6  # Si demande simple (1-2 agents) = Sonnet suffit",
  "token_budget_target": "≤4k tokens/executive brief (vs ~5k baseline)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
