# Orchestrateur / Agent Master - Recommandation SkillMaker

## Verdict

Ne fais pas un mega-agent master qui contient toute la connaissance NeedHelp. C'est le pattern actuel de `Jean` / `Sophie` / `Michel` dans plusieurs endroits, et il devient trop lourd, fragile, et difficile à tester.

La meilleure architecture : **un routeur fin + des agents spécialistes + des skills testables**.

## Architecture cible

```mermaid
flowchart TD
  U["Demande utilisateur"] --> R["L0 Master Router"]
  R --> I["L1 Intake & Daily Ops"]
  R --> A["L2 Ads"]
  R --> S["L2 SEO / Sanity"]
  R --> C["L2 CRM / Braze"]
  R --> D["L2 Data / Tracking"]
  R --> M["L2 Marketplace / Supply"]
  R --> Q["L3 Quality & Skill Smith"]
```

## Rôle du Master Router

Le master ne doit faire que 6 choses :

1. Identifier l'intention réelle.
2. Choisir le bon domaine ou refuser le mauvais skill.
3. Grouper les demandes en batch.
4. Définir le format de sortie.
5. Appliquer les règles transverses NeedHelp : pas de théorie inutile, pas de dev supposé, impact business d'abord.
6. Lancer une validation finale ou router vers Quality.

Il ne doit pas contenir les workflows Ads, SEO, Braze, Sanity, etc. Ces workflows doivent rester dans les skills spécialistes.

## Recommandation sur Jean / Sophie / Michel

- **Jean** : garder comme routeur synchrone / executive dispatcher, mais réduire fortement. Il doit router, pas exécuter.
- **Sophie** : garder comme intake asynchrone / daily intelligence, mais son skill actuel est trop gros. Le découper en références : carry-forward, scan, daily-note, weekly-Mathieu, Bruce handoff.
- **Michel / Skill-Smith** : garder comme Quality System. Il ne doit pas être master généraliste ; il doit auditer, scorer, maintenir les skills et détecter les régressions.

## Registry

Créer un registry unique avec pour chaque skill :

- `name`
- domaine
- owner agent
- should-trigger
- should-not-trigger
- inputs attendus
- output contract
- risques
- eval status

Le master lit le registry, pas les 85 `SKILL.md`.

## Règle de design

Si un agent master doit lire plus de 1 500-2 000 mots avant d'agir, il est déjà trop gros.

## Skills disponibles dans la proposition

- `ab-test-results-interpreter`
- `ad-creative-refresher`
- `adele-ads`
- `ads-daily-optimizer`
- `ads-morning-briefing`
- `anti-disintermediation-monitor`
- `archi-doc`
- `billing-guard`
- `bp-weekly-analyzer`
- `braze-automation-architect`
- `bruno-marketplace`
- `bulk-generator`
- `camille-crm`
- `churn-reactivation-strategist`
- `cohort-analyzer`
- `competitor-intel`
- `competitor-news-weekly`
- `content-atomizer`
- `cron-doctor`
- `dashboard-builder`
- `data-sentinel`
- `diane-data`
- `email-lifecycle-builder`
- `experiment-designer`
- `export-bridge`
- `ga4-insights-extractor`
- `goal-runner`
- `google-ads-wasted-spend-auditor`
- `gtm-serverside-helper`
- `insights-miner`
- `jacqueline`
- `jean`
- `landing-page-copywriter`
- `landing-page-optimizer`
- `lola-social`
- `lp-sea-bulk-duplicator`
- `lp-sea-content-injector`
- `lp-sea-faq-builder`
- `lp-sea-link-validator`
- `lp-sea-pricing-researcher`
- `marketplace-health-analyzer`
- `metabase-query-builder`
- `michel`
- `morning-workflow`
- `needhelp-brand-context`
- `newsletter-content-generator`
- `newsletter-html-generator`
- `newsletter-pipeline`
- `notion-slack-formatter`
- `partner-reporter`
- `pierre`
- `platform-publisher`
- `postage-cluster-analyzer`
- `postage-yoy-pipeline`
- `pricing-take-rate-modeler`
- `provider-onboarding-optimizer`
- `provider-recruiter`
- `qa-reviewer`
- `referral-program-designer`
- `remarketing-orchestrator`
- `review-intelligence`
- `sanity-page-build`
- `sanity-page-push`
- `search-console-analyzer`
- `seasonal-campaign-planner`
- `seo-daily-executor-content`
- `seo-orphaned-city-cleanup`
- `seo-programmatic-generator`
- `seo-qat-writer`
- `seo-sanity-page-builder`
- `seo-tech-corrections-writer`
- `skill-smith`
- `slack-daily-intel`
- `social-content-planner`
- `social-copy-generator`
- `social-seasonality-radar`
- `social-trends-scout`
- `sophie`
- `supply-quality-scorer`
- `theo-seo`
- `unit-economics-calculator`
- `veille-formation-digest`
- `weekly-growth-dashboard`
- `weekly-growth-recap`
- `wiki-gardener`
