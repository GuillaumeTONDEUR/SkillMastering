# SkillMaker Review - jacqueline

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 36/100
- Original status: blocked
- Findings: P0=1, P1=1, P2=3

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P0 `missing-description`**: Frontmatter is missing `description`. Correction: Describe what the skill does and when to use it.
- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: created, manages, mode, number, peer_of, protocol, recommended_model, recommended_model_billing_guard, recommended_model_data_sentinel, reports_to, tier_max, token_budget_target, type, version. Correction: Keep only standard fields unless the target client requires these.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "type": "pureplayer-orchestrator",
  "number": "57",
  "version": "1.0",
  "created": "2026-04-21",
  "reports_to": "Jean (#00)",
  "peer_of": "[Michel (#48), Pierre (#25)]",
  "manages": "[01-data-sentinel, 02-dashboard-builder, 03-billing-guard, 04-partner-reporter, 05-partner-page-duplicator]",
  "mode": "semi-autonome",
  "protocol": "needhelp-skills/pureplayer-team/00-pureplayer-protocol.md",
  "tier_max": "2",
  "recommended_model": "sonnet-4-6  # Orchestration mensuelle + synthèse partner reports. Pas de création haute valeur.",
  "recommended_model_data_sentinel": "haiku-4-5  # Check données = déterministe",
  "recommended_model_billing_guard": "haiku-4-5  # Alertes Stripe = règles seuils",
  "token_budget_target": "≤3k tokens/morning weekly run (lundi)"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
