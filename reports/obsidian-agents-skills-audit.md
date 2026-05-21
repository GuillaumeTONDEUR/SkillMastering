# Audit skill par skill - Codex `.agents/skills`

Source audit?e : `C:/Users/guill/Documents/obsidian-vault/.agents/skills`
Mode : lecture seule sur le vault. Rapport g?n?r? hors vault dans SkillMaker.

## Synth?se

- Skills audit?s : 85
- Score min / m?dian / max : 36 / 49 / 61
- Statuts : {'revise': 49, 'blocked': 36}
- Findings : {'P1': 218, 'P2': 283, 'P0': 87}

## Table globale

| # | Skill | Score | Statut | P0 | P1 | P2 | Axes principaux |
|---:|---|---:|---|---:|---:|---:|---|
| 1 | `dashboard-builder` | 36 | blocked | 1 | 1 | 3 | missing-description, nonstandard-frontmatter, missing-output-evals |
| 2 | `jacqueline` | 36 | blocked | 1 | 1 | 3 | missing-description, nonstandard-frontmatter, missing-output-evals |
| 3 | `billing-guard` | 37 | blocked | 1 | 2 | 3 | missing-description, nonstandard-frontmatter, no-validation-loop |
| 4 | `platform-publisher` | 37 | blocked | 1 | 2 | 3 | missing-description, nonstandard-frontmatter, no-validation-loop |
| 5 | `weekly-growth-dashboard` | 40 | blocked | 1 | 1 | 2 | missing-frontmatter, missing-output-evals, missing-trigger-evals |
| 6 | `archi-doc` | 41 | blocked | 1 | 4 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 7 | `marketplace-agent` | 41 | blocked | 1 | 3 | 4 | name-dir-mismatch, nonstandard-frontmatter, weak-trigger-contract |
| 8 | `cron-doctor` | 41 | blocked | 1 | 4 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 9 | `data-agent` | 41 | blocked | 1 | 5 | 4 | name-dir-mismatch, nonstandard-frontmatter, weak-trigger-contract |
| 10 | `insights-miner` | 41 | blocked | 2 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 11 | `qa-reviewer` | 41 | blocked | 1 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 12 | `bulk-generator` | 42 | blocked | 1 | 1 | 3 | missing-description, nonstandard-frontmatter, missing-output-evals |
| 13 | `crm-agent` | 42 | blocked | 1 | 4 | 4 | name-dir-mismatch, nonstandard-frontmatter, weak-trigger-contract |
| 14 | `data-sentinel` | 42 | blocked | 1 | 1 | 3 | missing-description, nonstandard-frontmatter, missing-output-evals |
| 15 | `export-bridge` | 42 | blocked | 1 | 1 | 3 | missing-description, nonstandard-frontmatter, missing-output-evals |
| 16 | `social-agent` | 42 | blocked | 1 | 4 | 4 | name-dir-mismatch, nonstandard-frontmatter, weak-trigger-contract |
| 17 | `notion-slack-formatter` | 42 | blocked | 1 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 18 | `partner-reporter` | 42 | blocked | 1 | 1 | 3 | missing-description, nonstandard-frontmatter, missing-output-evals |
| 19 | `sophie` | 44 | blocked | 14 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 20 | `jean` | 45 | blocked | 8 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 21 | `michel` | 45 | blocked | 4 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 22 | `seo-qat-writer` | 45 | blocked | 3 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 23 | `skill-smith` | 45 | blocked | 1 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 24 | `ads-morning-briefing` | 46 | blocked | 6 | 3 | 3 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 25 | `experiment-designer` | 46 | revise | 0 | 3 | 3 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 26 | `ads-agent` | 47 | blocked | 2 | 3 | 4 | name-dir-mismatch, nonstandard-frontmatter, weak-trigger-contract |
| 27 | `competitor-news-weekly` | 47 | blocked | 1 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 28 | `wiki-gardener` | 47 | blocked | 2 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 29 | `competitor-intel` | 48 | blocked | 1 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, broken-reference |
| 30 | `ga4-insights-extractor` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 31 | `landing-page-optimizer` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 32 | `lp-sea-faq-builder` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 33 | `lp-sea-link-validator` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 34 | `lp-sea-pricing-researcher` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 35 | `morning-workflow` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 36 | `newsletter-content-generator` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 37 | `search-console-analyzer` | 48 | revise | 0 | 3 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 38 | `anti-disintermediation-monitor` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 39 | `churn-reactivation-strategist` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 40 | `google-ads-wasted-spend-auditor` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 41 | `landing-page-copywriter` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 42 | `needhelp-brand-context` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 43 | `pierre` | 49 | blocked | 16 | 3 | 3 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 44 | `provider-onboarding-optimizer` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 45 | `provider-recruiter` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 46 | `review-intelligence` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 47 | `seasonal-campaign-planner` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 48 | `supply-quality-scorer` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 49 | `seo-agent` | 49 | blocked | 2 | 4 | 3 | name-dir-mismatch, nonstandard-frontmatter, weak-trigger-contract |
| 50 | `unit-economics-calculator` | 49 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 51 | `remarketing-orchestrator` | 51 | revise | 0 | 2 | 3 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 52 | `seo-orphaned-city-cleanup` | 52 | blocked | 2 | 2 | 4 | weak-trigger-contract, missing-negative-triggers, broken-reference |
| 53 | `veille-formation-digest` | 52 | blocked | 1 | 2 | 4 | weak-trigger-contract, missing-negative-triggers, generic-filler |
| 54 | `ab-test-results-interpreter` | 53 | revise | 0 | 3 | 2 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 55 | `lp-sea-bulk-duplicator` | 53 | revise | 0 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 56 | `lp-sea-content-injector` | 53 | revise | 0 | 2 | 4 | nonstandard-frontmatter, weak-trigger-contract, missing-negative-triggers |
| 57 | `email-lifecycle-builder` | 54 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 58 | `goal-runner` | 54 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 59 | `newsletter-pipeline` | 54 | blocked | 1 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, broken-reference |
| 60 | `pricing-take-rate-modeler` | 54 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 61 | `referral-program-designer` | 54 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 62 | `seo-daily-executor-content` | 54 | blocked | 2 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, broken-reference |
| 63 | `seo-tech-corrections-writer` | 54 | blocked | 1 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, broken-reference |
| 64 | `social-trends-scout` | 54 | blocked | 1 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, broken-reference |
| 65 | `cohort-analyzer` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 66 | `content-atomizer` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 67 | `marketplace-health-analyzer` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 68 | `metabase-query-builder` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 69 | `postage-yoy-pipeline` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 70 | `seo-programmatic-generator` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 71 | `seo-sanity-page-builder` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 72 | `slack-daily-intel` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 73 | `social-copy-generator` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 74 | `weekly-growth-recap` | 55 | revise | 0 | 3 | 3 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 75 | `sanity-page-build` | 58 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 76 | `ad-creative-refresher` | 59 | revise | 0 | 3 | 2 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 77 | `gtm-serverside-helper` | 59 | revise | 0 | 2 | 4 | missing-negative-triggers, no-validation-loop, generic-filler |
| 78 | `ads-daily-optimizer` | 60 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 79 | `newsletter-html-generator` | 60 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 80 | `postage-cluster-analyzer` | 60 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 81 | `sanity-page-push` | 60 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 82 | `social-content-planner` | 60 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 83 | `social-seasonality-radar` | 60 | revise | 0 | 2 | 3 | weak-trigger-contract, missing-negative-triggers, missing-output-evals |
| 84 | `bp-weekly-analyzer` | 61 | revise | 0 | 3 | 4 | weak-trigger-contract, missing-negative-triggers, no-validation-loop |
| 85 | `braze-automation-architect` | 61 | revise | 0 | 2 | 3 | missing-negative-triggers, no-validation-loop, missing-output-evals |

## Audits d?taill?s

### dashboard-builder

- Chemin : `dashboard-builder`
- Score : **36/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: cadence, created, number, parent, protocol, tier_max, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### jacqueline

- Chemin : `jacqueline`
- Score : **36/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, manages, mode, number, peer_of, protocol, recommended_model, recommended_model_billing_guard, recommended_model_data_sentinel, reports_to, tier_max, token_budget_target, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### billing-guard

- Chemin : `billing-guard`
- Score : **37/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: cadence, created, number, parent, protocol, tier_max, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### platform-publisher

- Chemin : `platform-publisher`
- Score : **37/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: callable_by, created, depends_on_mcps, purpose, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### weekly-growth-dashboard

- Chemin : `weekly-growth-dashboard`
- Score : **40/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=2
- Scores par dimension : `trigger_contract`=0, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=7

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-frontmatter` | SKILL.md has no YAML frontmatter. | Add `---`, `name`, and `description` at the top. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### archi-doc

- Chemin : `archi-doc`
- Score : **41/100**
- Statut : `blocked`
- Findings : P0=1, P1=4, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=0, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, owner, parent_orchestrator, protocol, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-agent-protocol.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |
| P1 | `absolute-personal-path` | Personal absolute path detected. | Use relative paths from the skill root or placeholders. |

### bruno-marketplace

- Chemin : `marketplace-agent`
- Score : **41/100**
- Statut : `blocked`
- Findings : P0=1, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `name-dir-mismatch` | `name` (bruno-marketplace) does not match directory (marketplace-agent). | Rename the folder or update frontmatter. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_pricing_modeler, token_budget_target, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### cron-doctor

- Chemin : `cron-doctor`
- Score : **41/100**
- Statut : `blocked`
- Findings : P0=1, P1=4, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=0, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: archived_on, archived_reason, created, owner, parent_orchestrator, protocol, status, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-agent-protocol.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |
| P1 | `absolute-personal-path` | Personal absolute path detected. | Use relative paths from the skill root or placeholders. |

### diane-data

- Chemin : `data-agent`
- Score : **41/100**
- Statut : `blocked`
- Findings : P0=1, P1=5, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=0, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `name-dir-mismatch` | `name` (diane-data) does not match directory (data-agent). | Rename the folder or update frontmatter. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_ab_test_interpreter, recommended_model_metabase_queries, recommended_model_unit_eco_modeling, token_budget_target, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |
| P1 | `absolute-personal-path` | Personal absolute path detected. | Use relative paths from the skill root or placeholders. |

### insights-miner

- Chemin : `insights-miner`
- Score : **41/100**
- Statut : `blocked`
- Findings : P0=2, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, cron, new_scope_2026-04-28, owner, parent_orchestrator, protocol, status, type, unarchived_extends_scope, unarchived_on, unarchived_reason, updated, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-agent-protocol.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../growth-team/00-growth-protocol.md#142-monthly-retrospective-1er-du-mois | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### qa-reviewer

- Chemin : `qa-reviewer`
- Score : **41/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, owner, parent_orchestrator, protocol, special_role, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-agent-protocol.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### bulk-generator

- Chemin : `bulk-generator`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: callable_by, created, depends_on, purpose, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### camille-crm

- Chemin : `crm-agent`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=4, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `name-dir-mismatch` | `name` (camille-crm) does not match directory (crm-agent). | Rename the folder or update frontmatter. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_braze_canvas_complex, token_budget_target, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### data-sentinel

- Chemin : `data-sentinel`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: cadence, created, number, parent, protocol, tier_max, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### export-bridge

- Chemin : `export-bridge`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: callable_by, created, produces, purpose, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### lola-social

- Chemin : `social-agent`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=4, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `name-dir-mismatch` | `name` (lola-social) does not match directory (social-agent). | Rename the folder or update frontmatter. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_trends_scout, token_budget_target, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### notion-slack-formatter

- Chemin : `notion-slack-formatter`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: deprecated_date, deprecated_reason, status. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P0 | `broken-reference` | Referenced file does not exist: url | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### partner-reporter

- Chemin : `partner-reporter`
- Score : **42/100**
- Statut : `blocked`
- Findings : P0=1, P1=1, P2=3
- Scores par dimension : `trigger_contract`=0, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P0 | `missing-description` | Frontmatter is missing `description`. | Describe what the skill does and when to use it. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: cadence, created, mcp_required, number, parent, protocol, tier_max, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### sophie

- Chemin : `sophie`
- Score : **44/100**
- Statut : `blocked`
- Findings : P0=14, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=8, `workflow`=11, `progressive_disclosure`=5, `scripts`=4, `evals`=4, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, hierarchy_role, last_updated, learnings_path, level, owner, peer_l1, recommended_model, recommended_model_cleanup, reports_to, token_budget_target, type, version, write_zone. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `skill-md-too-long` | Body has 913 lines. | Move detail into focused files under `references/`. |
| P2 | `generic-filler` | Generic filler detected: best practices. | Replace generic advice with concrete project-specific procedure. |
| P0 | `broken-reference` | Referenced file does not exist: orchestrators/sophie-input/reminders/{file}.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/00-business-unit-framework.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../2026-04-21.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: raw/outputs/sophie/signals/2026-04-22_0745_signals.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: raw/outputs/bruce/2026-04-22.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: raw/outputs/sophie/signals/2026-04-21_1900_signals.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: raw/outputs/sophie/signals/2026-04-22_0745_signals.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: orchestrators/sophie-input/briefs/2026-04-22_to-pierre_cvr-drop.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../2026-04-22.md#bing-investigation | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../2026-04-19.md#sanity-cdn | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: wiki/synthesis/autonomy-roadmap-p13-q2-q3-2026.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../projects/lola-social/PROCESS-CANVA-BULK.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: 2026-04-27_sophie-cleanup.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### jean

- Chemin : `jean`
- Score : **45/100**
- Statut : `blocked`
- Findings : P0=8, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, level, manages, owner, peer_l1, recommended_model, recommended_model_dispatch_simple, reports_to, token_budget_target, type, updated, version, write_zone. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../adwords/briefs/2026-04-22_brief-ads.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../outputs/pierre/daily-brief-2026-04-22.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../adwords/briefs/2026-04-21_brief-ads.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../outputs/marketplace-agent/reputation-2026-04-22.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../outputs/pierre/daily-brief-2026-04-22.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: chemin relatif depuis raw/daily/ | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../projects/michel-system/submissions/2026-04-28_p12-1-wiki-integration-healthcheck.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/synthesis/page.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### michel

- Chemin : `michel`
- Score : **45/100**
- Statut : `blocked`
- Findings : P0=4, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: level, manages_l3, manages_l3_archived, mode, owner, peers_l1, peers_l2, recommended_model, recommended_model_wiki_gardener, reports_to, token_budget_target, type, updated, version, write_zone. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../michel-team/00-agent-protocol.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: submissions/archi-doc-2026-04-22-diff.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../../needhelp-skills/70-seo-draft-qa/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: submissions/cron-doctor-2026-04-22-healthcheck.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### seo-qat-writer

- Chemin : `seo-qat-writer`
- Score : **45/100**
- Statut : `blocked`
- Findings : P0=3, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: recommended_model. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/concepts/system/web-content-injection-policy.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: URL | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: URL | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### skill-smith

- Chemin : `skill-smith`
- Score : **45/100**
- Statut : `blocked`
- Findings : P0=1, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, owner, parent_orchestrator, protocol, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-agent-protocol.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### ads-morning-briefing

- Chemin : `ads-morning-briefing`
- Score : **46/100**
- Statut : `blocked`
- Findings : P0=6, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=4, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: deprecated_date, deprecated_reason, status. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P0 | `broken-reference` | Referenced file does not exist: ../../projects/michel-system/submissions/2026-04-28_p12-1-wiki-integration-healthcheck.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/concepts/ads/google-ads-needhelp-strategy.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/entities/tools/google-ads.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/synthesis/MASTER_ROADMAP-DAILY.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/synthesis/growth-3-0-roadmap-q2-2026.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/entities/competitors/yoojo.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### experiment-designer

- Chemin : `experiment-designer`
- Score : **46/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=4, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: recommended_model. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### adele-ads

- Chemin : `ads-agent`
- Score : **47/100**
- Statut : `blocked`
- Findings : P0=2, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `name-dir-mismatch` | `name` (adele-ads) does not match directory (ads-agent). | Rename the folder or update frontmatter. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_deep_dive, token_budget_target, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-growth-protocol.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### competitor-news-weekly

- Chemin : `competitor-news-weekly`
- Score : **47/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: archived_date, archived_reason, deprecated, deprecated_date, deprecated_grace_until, deprecated_reason, deprecated_replacement, status. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/concepts/system/web-content-injection-policy.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### wiki-gardener

- Chemin : `wiki-gardener`
- Score : **47/100**
- Statut : `blocked`
- Findings : P0=2, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, extends, owner, parent_orchestrator, protocol, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-agent-protocol.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: wiki/... | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### competitor-intel

- Chemin : `competitor-intel`
- Score : **48/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/concepts/system/web-content-injection-policy.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### ga4-insights-extractor

- Chemin : `ga4-insights-extractor`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: auth, created, depends_on_mcps, depends_on_python, domain, fallback, owner, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### landing-page-optimizer

- Chemin : `landing-page-optimizer`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### lp-sea-faq-builder

- Chemin : `lp-sea-faq-builder`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, parent_project, parent_skill, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### lp-sea-link-validator

- Chemin : `lp-sea-link-validator`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, parent_project, parent_skill, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### lp-sea-pricing-researcher

- Chemin : `lp-sea-pricing-researcher`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, parent_project, parent_skill, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### morning-workflow

- Chemin : `morning-workflow`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, display_name, estimated_duration, mode, output_format, owner, runs_log_dir, trigger, trigger_path_bat, type, version, wiki_citations_obligatoires. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### newsletter-content-generator

- Chemin : `newsletter-content-generator`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: number. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### search-console-analyzer

- Chemin : `search-console-analyzer`
- Score : **48/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: auto_run, brief_ref, consumed_by, updated, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### anti-disintermediation-monitor

- Chemin : `anti-disintermediation-monitor`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### churn-reactivation-strategist

- Chemin : `churn-reactivation-strategist`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### google-ads-wasted-spend-auditor

- Chemin : `google-ads-wasted-spend-auditor`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### landing-page-copywriter

- Chemin : `landing-page-copywriter`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### needhelp-brand-context

- Chemin : `needhelp-brand-context`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### pierre

- Chemin : `pierre`
- Score : **49/100**
- Statut : `blocked`
- Findings : P0=16, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=4, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, manages, mode_q2_2026, mode_q3_2026, owner, peers_l2, recommended_model, recommended_model_gates, replaces, reports_to, token_budget_target, type, updated, version, write_zone. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/INDEX.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/01-adele-ads/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/02-theo-seo/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/03-camille-crm/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/04-lola-social/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/05-bruno-marketplace/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/06-diane-data/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../64-victor-conversion/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../64-victor-conversion/SKILL.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/00-growth-protocol.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../adwords/briefs/2026-04-22_brief-ads.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../adwords/briefs/2026-04-21_brief-ads.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../outputs/marketplace-agent/reputation-2026-04-22.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../../outputs/marketplace-agent/reputation-2026-04-21.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: chemin relatif depuis le brief Pierre | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../growth-team/00-growth-protocol.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### provider-onboarding-optimizer

- Chemin : `provider-onboarding-optimizer`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### provider-recruiter

- Chemin : `provider-recruiter`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### review-intelligence

- Chemin : `review-intelligence`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### seasonal-campaign-planner

- Chemin : `seasonal-campaign-planner`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### supply-quality-scorer

- Chemin : `supply-quality-scorer`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### theo-seo

- Chemin : `seo-agent`
- Score : **49/100**
- Statut : `blocked`
- Findings : P0=2, P1=4, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=4, `security`=4, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `name-dir-mismatch` | `name` (theo-seo) does not match directory (seo-agent). | Rename the folder or update frontmatter. |
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: aliases, created, display_name, domain, owner, parent_orchestrator, protocol, recommended_model, recommended_model_city_cleanup, recommended_model_programmatic, recommended_model_qat_articles, token_budget_target_quotidien, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `long-without-disclosure` | Long SKILL.md without references directory. | Split examples, schemas, and deep reference material out of the main file. |
| P0 | `broken-reference` | Referenced file does not exist: D:/Codex/projects/theo-seo/monitor/position-tracking/README.md | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../00-business-unit-framework.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### unit-economics-calculator

- Chemin : `unit-economics-calculator`
- Score : **49/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### remarketing-orchestrator

- Chemin : `remarketing-orchestrator`
- Score : **51/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=4, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### seo-orphaned-city-cleanup

- Chemin : `seo-orphaned-city-cleanup`
- Score : **52/100**
- Statut : `blocked`
- Findings : P0=2, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=8, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: /content/prestation/... | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: /content/prestation/[service]/[ville]-[codepostal] | Create the file or fix the relative link. |
| P2 | `script-no-cli-help` | Python script lacks obvious CLI/help interface: cleanup_city_links.py | Add argparse with useful errors and examples. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### veille-formation-digest

- Chemin : `veille-formation-digest`
- Score : **52/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=8, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P2 | `generic-filler` | Generic filler detected: best practices. | Replace generic advice with concrete project-specific procedure. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/concepts/system/web-content-injection-policy.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### ab-test-results-interpreter

- Chemin : `ab-test-results-interpreter`
- Score : **53/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=2
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=4, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### lp-sea-bulk-duplicator

- Chemin : `lp-sea-bulk-duplicator`
- Score : **53/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, parent_project, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### lp-sea-content-injector

- Chemin : `lp-sea-content-injector`
- Score : **53/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=3

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `nonstandard-frontmatter` | Non-standard frontmatter fields: created, domain, owner, parent_project, parent_skill, type, version. | Keep only standard fields unless the target client requires these. |
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### email-lifecycle-builder

- Chemin : `email-lifecycle-builder`
- Score : **54/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### goal-runner

- Chemin : `goal-runner`
- Score : **54/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### newsletter-pipeline

- Chemin : `newsletter-pipeline`
- Score : **54/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: computer://Braze/Newsletters/newsletter_{sujet}_{DDMMYY}.html | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### pricing-take-rate-modeler

- Chemin : `pricing-take-rate-modeler`
- Score : **54/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### referral-program-designer

- Chemin : `referral-program-designer`
- Score : **54/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=4, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### seo-daily-executor-content

- Chemin : `seo-daily-executor-content`
- Score : **54/100**
- Statut : `blocked`
- Findings : P0=2, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: {url_full} | Create the file or fix the relative link. |
| P0 | `broken-reference` | Referenced file does not exist: ../outputs/seo-articles/{filename} | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### seo-tech-corrections-writer

- Chemin : `seo-tech-corrections-writer`
- Score : **54/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../outputs/seo-articles/{filename} | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### social-trends-scout

- Chemin : `social-trends-scout`
- Score : **54/100**
- Statut : `blocked`
- Findings : P0=1, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=4, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P0 | `broken-reference` | Referenced file does not exist: ../../wiki/concepts/system/web-content-injection-policy.md | Create the file or fix the relative link. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### cohort-analyzer

- Chemin : `cohort-analyzer`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### content-atomizer

- Chemin : `content-atomizer`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### marketplace-health-analyzer

- Chemin : `marketplace-health-analyzer`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### metabase-query-builder

- Chemin : `metabase-query-builder`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### postage-yoy-pipeline

- Chemin : `postage-yoy-pipeline`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### seo-programmatic-generator

- Chemin : `seo-programmatic-generator`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### seo-sanity-page-builder

- Chemin : `seo-sanity-page-builder`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### slack-daily-intel

- Chemin : `slack-daily-intel`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### social-copy-generator

- Chemin : `social-copy-generator`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### weekly-growth-recap

- Chemin : `weekly-growth-recap`
- Score : **55/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### sanity-page-build

- Chemin : `sanity-page-build`
- Score : **58/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=8, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### ad-creative-refresher

- Chemin : `ad-creative-refresher`
- Score : **59/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=2
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=4, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |

### gtm-serverside-helper

- Chemin : `gtm-serverside-helper`
- Score : **59/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=4
- Scores par dimension : `trigger_contract`=11, `specificity`=8, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P2 | `generic-filler` | Generic filler detected: best practices. | Replace generic advice with concrete project-specific procedure. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### ads-daily-optimizer

- Chemin : `ads-daily-optimizer`
- Score : **60/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### newsletter-html-generator

- Chemin : `newsletter-html-generator`
- Score : **60/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### postage-cluster-analyzer

- Chemin : `postage-cluster-analyzer`
- Score : **60/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### sanity-page-push

- Chemin : `sanity-page-push`
- Score : **60/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### social-content-planner

- Chemin : `social-content-planner`
- Score : **60/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### social-seasonality-radar

- Chemin : `social-seasonality-radar`
- Score : **60/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=11, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### bp-weekly-analyzer

- Chemin : `bp-weekly-analyzer`
- Score : **61/100**
- Statut : `revise`
- Findings : P0=0, P1=3, P2=4
- Scores par dimension : `trigger_contract`=5, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=10, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P1 | `weak-trigger-contract` | Description does not clearly say when to use the skill. | Rewrite the description with `Use when...` contexts and near-miss exclusions. |
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P2 | `script-no-cli-help` | Python script lacks obvious CLI/help interface: parse_bp_csv.py | Add argparse with useful errors and examples. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |

### braze-automation-architect

- Chemin : `braze-automation-architect`
- Score : **61/100**
- Statut : `revise`
- Findings : P0=0, P1=2, P2=3
- Scores par dimension : `trigger_contract`=11, `specificity`=10, `workflow`=6, `progressive_disclosure`=10, `scripts`=4, `evals`=0, `security`=10, `portability`=10

| Priorit? | Code | Probl?me | Correction recommand?e |
|---|---|---|---|
| P2 | `missing-negative-triggers` | No near-miss or should-not-trigger guidance detected. | Add negative trigger cases to the description or evals. |
| P1 | `no-validation-loop` | No validation or verification loop detected. | Add a `Validation Gate` section before final output. |
| P1 | `missing-output-evals` | No `evals/evals.json` found. | Add 2-5 realistic task evals before relying on the skill. |
| P2 | `missing-trigger-evals` | No `evals/trigger-evals.json` found. | Add should-trigger and should-not-trigger prompts. |
| P2 | `no-baseline-mention` | No baseline comparison guidance detected. | Compare outputs with skill vs without skill or previous version. |
