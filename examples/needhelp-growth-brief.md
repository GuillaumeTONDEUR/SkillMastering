# NeedHelp Growth Skill Brief Example

## Mission

Create a skill that helps a solo Growth Manager reduce paid acquisition CAC and prioritize SEO actions for a French home-services marketplace.

## Context

- Company: NeedHelp, French marketplace for home services.
- Stack: Google Ads, Meta Ads, Bing Ads, Braze, Sanity CMS front access only, Metabase, Search Console + BigQuery, server-side GTM.
- Constraints: no dev resources, no codebase access, decisions must be batchable.
- Priorities: reduce high CAC, grow SEO against strong organic competitors.

## Real Prompts

1. "Audit mes campagnes Google Ads et donne-moi les coupes budget / reallocations a faire cette semaine pour baisser le CAC sans casser le volume."
2. "J'ai exporte Search Console + BigQuery, trouve les pages ou je dois pousser le SEO contre les concurrents qui prennent l'organique."
3. "Je veux un plan Braze pour reactiver les leads non convertis sans cannibaliser l'acquisition payante."

## Expected Outputs

- Action list prioritized by impact, confidence, effort.
- Batch changes, not one-by-one recommendations.
- Clear assumptions and checks to run in Metabase/Search Console/Ads UI.

## Agent Mistakes To Prevent

- Giving generic acquisition theory.
- Asking for dev changes when none are available.
- Recommending tiny incremental tests instead of grouped actions.
- Ignoring CAC vs volume tradeoffs.

## Trigger Contract

Should trigger:
- CAC reduction, paid search budget reallocation, campaign audit, SEO prioritization, Braze lifecycle activation.

Should not trigger:
- Generic marketing definitions.
- Requests that need code deployment.
