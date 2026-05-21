# Audit externe du vault - architecture agents / skills

Source auditee en lecture seule : `C:/Users/guill/Documents/obsidian-vault`.

## Verdict

Le vault a deja la bonne intention architecturale : Codex doit etre un adapter layer, pas une migration brute de tous les skills Claude. C'est ecrit dans `AGENTS.md`, `codex/README.md` et `codex/skills-map.md`.

Le probleme actuel est que cette intention est contredite par `.agents/skills/`, qui contient 85 copies completes de skills. Ces copies flattenees creent trois risques :

1. Divergence entre `needhelp-skills/` et `.agents/skills/`.
2. Chemins relatifs casses parce que les skills ne sont plus dans leur dossier source.
3. Confusion de routage : le master peut charger trop de contexte ou le mauvais skill.

## Ce que veut dire "registry unique"

Un registry n'est pas un nouveau gros skill. C'est une table de routage courte que le master lit avant d'ouvrir un skill complet.

Aujourd'hui, `codex/skills-map.md` est deja un registry partiel :

- source du skill ;
- owner Codex ;
- statut : `use_as_is`, `adapter_needed`, `deprecated`, `do_not_install` ;
- notes de fallback.

La version cible doit ajouter :

- `should_trigger` ;
- `should_not_trigger` ;
- `inputs_required` ;
- `output_contract` ;
- `risk_tier` ;
- `eval_status` ;
- `canonical_source`.

Impact : le master lit une ligne de registry pour choisir le bon agent/skill, puis ouvre seulement le skill retenu.

## Audit des liens dans `.agents/skills`

Lecture des liens Markdown des 85 skills Codex :

- 66 liens manquants meme depuis la racine du vault.
- 9 liens sont des placeholders (`URL`, `{filename}`, `/content/prestation/...`).
- 2 liens seulement sont valides depuis la racine du vault mais pas depuis le dossier skill.
- 5 liens sont valides depuis le dossier skill.

Conclusion : le probleme n'est pas seulement la copie dans SkillMaker. Une partie de `.agents/skills` est deja fragile dans le vault parce que des liens viennent de l'ancien emplacement `needhelp-skills/` ou de dossiers numerotes.

## Implications concretes des roles

### Jean = routeur synchrone leger

Avant : Jean peut devenir un manager-executeur qui contient trop de logique et tente de resoudre lui-meme.

Apres :

- Jean lit le registry.
- Jean choisit Adele / Theo / Camille / Diane / etc.
- Jean produit un dispatch ou un executive brief.
- Jean n'execute pas les workflows Ads/SEO/CRM sauf demande explicite.

Impact operationnel :

- moins de contexte charge ;
- moins de doublons ;
- decisions GT plus courtes ;
- les erreurs sont imputables au bon agent specialiste.

Fichiers a ajuster :

- `codex/agents/jean.md`
- `needhelp-skills/00-jean/SKILL.md`
- registry cible issu de `codex/skills-map.md`

### Sophie = intake / daily intelligence decoupee

Avant : `sophie/SKILL.md` est un mega-skill de pres de 900 lignes qui melange scan, daily, carry-forward, Bruce, weekly Mathieu, annotations, GA4, Slack/Gmail.

Apres :

- `SKILL.md` Sophie devient court : mission, sources, outputs, garde-fous.
- Le detail part en references :
  - `references/carry-forward.md`
  - `references/daily-prefill.md`
  - `references/slack-gmail-scan.md`
  - `references/weekly-mathieu.md`
  - `references/bruce-handoff.md`
  - `references/gt-annotations.md`

Impact operationnel :

- Sophie charge seulement le module utile.
- Les corrections GT sur un sous-process ne polluent pas tout le skill.
- Les evals deviennent possibles par sous-mode.
- La latence et le risque de confusion baissent.

### Michel / Skill-Smith = quality system

Avant : Michel peut devenir un meta-agent general qui discute architecture, skills, wiki, cron, QA, sans frontier claire.

Apres :

- Michel audite et maintient le systeme.
- Skill-Smith score les skills et propose les patchs.
- QA-reviewer verifie outputs critiques.
- Michel ne prend pas la place de Jean ni des agents metier.

Impact operationnel :

- qualite mesurable ;
- detection de regressions ;
- moins de refontes ad hoc ;
- une boucle hebdo : audit -> patch -> eval -> registry update.

### Agents specialistes

Chaque agent specialiste a un domaine, une zone d'ecriture et des skills associes.

- Adele : Ads / wasted spend / budget / exports.
- Theo : SEO / Sanity content / Search Console / QAT.
- Camille : CRM / Braze / newsletter.
- Diane : Data / Metabase / GA4 / unit economics.
- Bruno : marketplace / supply / reputation.
- Lola : social / Canva / calendar.
- Victor : CRO / LP / GTM / A/B.
- Jacqueline : pureplayer / partner reporting / billing.

Impact operationnel :

- le master route, le specialiste execute ;
- les risques Tier 2 restent visibles ;
- les evals sont par domaine, donc exploitables ;
- les outputs vont dans les bons dossiers projet.

## Mise en place recommandee

### Phase 1 - Source de verite

Decision : `needhelp-skills/` reste source canonique. `.agents/skills/` ne doit pas etre une copie complete long terme.

Action :

- garder `.agents/skills` temporairement ;
- ajouter dans le registry `canonical_source`;
- ne plus corriger manuellement deux versions.

### Phase 2 - Registry v2

Transformer `codex/skills-map.md` en registry exploitable par le master.

Format minimal par skill :

```yaml
name: google-ads-wasted-spend-auditor
canonical_source: needhelp-skills/06-google-ads-wasted-spend-auditor/SKILL.md
owner: adele
status: adapter_needed
should_trigger:
  - audit depenses Google Ads
  - search terms report
  - budget gaspille
should_not_trigger:
  - creation ads creatives
  - SEO
inputs_required:
  - search terms CSV or export
output_contract:
  - wasted spend by pattern
  - negative keyword recommendations
  - budget reallocation
risk_tier: 1
eval_status: missing
```

### Phase 3 - Master router

Creer ou renforcer un `master-router` court :

1. Lire le registry.
2. Choisir un owner.
3. Ouvrir uniquement le skill canonique retenu.
4. Verifier MCP/fallback dans `codex/mcp-capability-matrix.md`.
5. Produire l'action ou router.

### Phase 4 - Decoupage orchestrateurs

Priorite :

1. Sophie.
2. Jean.
3. Pierre.
4. Michel.

Objectif : `SKILL.md` sous 200 lignes, details en references.

### Phase 5 - Evals

Ajouter d'abord des evals aux workflows a fort impact :

1. Ads daily / wasted spend.
2. SEO QAT / Sanity.
3. Newsletter / Braze.
4. Search Console / Metabase.
5. Sophie daily prefill.
6. Jean executive brief.

## Decision importante

Ne pas transformer les 85 skills en 85 skills Codex autonomes. Ca donne une impression de puissance, mais en pratique cela augmente le bruit, les collisions et les divergences.

La bonne version est : registry court + adapters Codex + skills Claude canoniques lus a la demande.
