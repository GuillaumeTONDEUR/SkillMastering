# SkillMaker Review - theo-seo

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 49/100
- Original status: blocked
- Findings: P0=2, P1=4, P2=3

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P1 `name-dir-mismatch`**: `name` (theo-seo) does not match directory (seo-agent). Correction: Rename the folder or update frontmatter.
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_city_cleanup, recommended_model_programmatic, recommended_model_qat_articles, token_budget_target_quotidien, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `long-without-disclosure`**: Long SKILL.md without references directory. Correction: Split examples, schemas, and deep reference material out of the main file.
- **P0 `broken-reference`**: Referenced file does not exist: D:/Codex/projects/theo-seo/monitor/position-tracking/README.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../00-business-unit-framework.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.

## Migrated Non-Standard Frontmatter

```json
{
  "display_name": "🔍 Théo (SEO)",
  "aliases": "[seo-agent, seo-chief]",
  "type": "growth-agent",
  "version": "1.0",
  "created": "2026-04-17",
  "owner": "Pierre",
  "parent_orchestrator": "pierre (#25)",
  "protocol": "needhelp-skills/growth-team/00-growth-protocol.md",
  "domain": "SEO (on-page, technique, programmatic, QAT)",
  "recommended_model": "sonnet-4-6  # Default pour orchestration + cleanup + monitor. Opus pour articles QAT (vraie création).",
  "recommended_model_qat_articles": "opus-4-7  # #36 SEO QAT writer = création haute qualité multi-modules (analyse concurrentielle + rédaction experte + FAQ)",
  "recommended_model_programmatic": "sonnet-4-6  # #03 programmatic = templated, Sonnet ok",
  "recommended_model_city_cleanup": "haiku-4-5  # #53 cleanup = regex/déterministe",
  "token_budget_target_quotidien": "≤2k tokens (orchestration), ≤30k tokens (article QAT)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
