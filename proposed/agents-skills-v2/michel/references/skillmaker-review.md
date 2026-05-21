# SkillMaker Review - michel

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 45/100
- Original status: blocked
- Findings: P0=4, P1=3, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: level, manages_l3, manages_l3_archived, mode, owner, peers_l1, peers_l2, recommended_model, recommended_model_wiki_gardener, reports_to, token_budget_target, type, updated, version, write_zone. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P1 `long-without-disclosure`**: Long SKILL.md without references directory. Correction: Split examples, schemas, and deep reference material out of the main file.
- **P0 `broken-reference`**: Referenced file does not exist: ../michel-team/00-agent-protocol.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: submissions/archi-doc-2026-04-22-diff.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: ../../../needhelp-skills/70-seo-draft-qa/SKILL.md Correction: Create the file or fix the relative link.
- **P0 `broken-reference`**: Referenced file does not exist: submissions/cron-doctor-2026-04-22-healthcheck.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "meta-orchestrator",
  "version": "1.3",
  "updated": "2026-04-24",
  "owner": "Guillaume (GT)",
  "mode": "proposition-stricte   # Michel ne merge rien sans validation GT",
  "level": "L2   # avec Pierre + Jacqueline",
  "reports_to": "Jean (#00 MoM L1)",
  "peers_l2": "[pierre (#25), jacqueline (#57)]",
  "peers_l1": "[sophie (#00), jean (#00)]",
  "manages_l3": "[archi-doc, skill-smith, wiki-gardener, insights-miner, qa-reviewer]",
  "manages_l3_archived": "[cron-doctor]  # archivé 2026-04-28 (décision GT 2026-04-27). Insights-Miner ré-activé 2026-04-28 avec scope skill-learnings-aggregation.",
  "recommended_model": "haiku-4-5  # Vault audit, archi-doc sync, listdir = déterministe. Skill-smith review = Haiku ok. Wiki-gardener lint = Sonnet 4.6 si nuance requise.",
  "recommended_model_wiki_gardener": "sonnet-4-6  # Lint wiki = arbitrage qualité contenu, Sonnet plus sûr",
  "token_budget_target": "≤2k tokens/morning routine (vs ~5k baseline avant optim 30/04)",
  "write_zone": "projects/michel-system/"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
