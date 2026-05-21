# SkillMaker Review - competitor-news-weekly

This file documents the proposed v2 direction for this duplicated skill.

- Original score: 47/100
- Original status: blocked
- Findings: P0=1, P1=2, P2=4

## Main Changes Proposed

- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.
- Normalize frontmatter to portable `name` + `description` fields.
- Move non-standard frontmatter into this review file for traceability.
- Add task evals and trigger evals.
- Add an explicit validation gate focused on solo Growth Manager execution.

## Original Findings

- **P2 `nonstandard-frontmatter`**: Non-standard frontmatter fields: archived_date, archived_reason, deprecated, deprecated_date, deprecated_grace_until, deprecated_reason, deprecated_replacement, status. Correction: Keep only standard fields unless the target client requires these.
- **P1 `weak-trigger-contract`**: Description does not clearly say when to use the skill. Correction: Rewrite the description with `Use when...` contexts and near-miss exclusions.
- **P2 `missing-negative-triggers`**: No near-miss or should-not-trigger guidance detected. Correction: Add negative trigger cases to the description or evals.
- **P0 `broken-reference`**: Referenced file does not exist: ../../wiki/concepts/system/web-content-injection-policy.md Correction: Create the file or fix the relative link.
- **P1 `missing-output-evals`**: No `evals/evals.json` found. Correction: Add 2-5 realistic task evals before relying on the skill.
- **P2 `missing-trigger-evals`**: No `evals/trigger-evals.json` found. Correction: Add should-trigger and should-not-trigger prompts.
- **P2 `no-baseline-mention`**: No baseline comparison guidance detected. Correction: Compare outputs with skill vs without skill or previous version.

## Migrated Non-Standard Frontmatter

```json
{
  "status": "archived",
  "archived_date": "2026-05-07",
  "archived_reason": "Audit T2-SKILL-52 — zéro invocation depuis 2026-04-28. Replacement bruce-night-watcher (P12.3) en prod.",
  "deprecated": "true",
  "deprecated_date": "2026-04-28",
  "deprecated_grace_until": "2026-05-12",
  "deprecated_reason": "Sera absorbé par Bruce Night Watcher (P12.3) — calendrier hebdo 5 domaines incluant\nmardi SEA-Ads et mercredi tendances marché. Bruce déjà en production avec Lots A/B/1/2/3\nlivrés (cf wiki/synthesis/growth-3-0-roadmap-q2-2026.md). Grace étendue à 12/05 pour\nlaisser Bruce stabiliser sa cadence avant suppression. Si Bruce KO d'ici 12/05 → annule.\nAudit Vague 0 Chantier C plan ok-en-gros-je-elegant-hopcroft.md.",
  "deprecated_replacement": "bruce-night-watcher (P12.3) — scope élargi 5 domaines/semaine"
}
```

## Next Human Decisions

1. Decide whether this skill should remain standalone or be merged into a domain specialist.
2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.
3. Add near-miss negative trigger cases against sibling skills.
4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.
