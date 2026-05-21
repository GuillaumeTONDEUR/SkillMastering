---
name: goal-runner
description: >
  Active un mode objectif long-running pour Codex dans le vault NeedHelp. A utiliser quand GT
  veut donner un objectif et que l'agent continue sans s'arreter au diagnostic: executer tous
  les livrables Tier 0/1 faisables, garder le contexte vault, demander validation seulement
  pour Tier 2 live, actions destructives, credentials ou blocage reel. Peut etre invoque comme
  skill ou depuis la liste slash commands si Codex expose les skills actives. Use when the
  user asks to execute, audit, generate, prioritize, or improve work that clearly matches goal
  runner, especially NeedHelp growth, SEO, Ads, CRM, data, marketplace, social, Sanity, or
  orchestration workflows. Do not trigger for generic definitions, unrelated one-off
  questions, simple factual lookups, or when another more specific NeedHelp skill owns the
  task.
---

# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `goal-runner` workflow or asks for a concrete NeedHelp deliverable in the `goal runner` domain.

Do not use this skill for generic explanations, unrelated one-off questions, or tasks owned by a narrower skill.

## Operating Protocol

1. Confirm the task maps to this skill and not to a more specific peer.
2. If quality questions arise, read `references/skillmaker-review.md`.
3. Read only the source files needed for the current request.
4. Execute in batches; avoid asking the user to drive each step.
5. Produce the deliverable in the format requested by the user or by the original skill contract.
6. Run the validation gate before final output.

## Validation Gate

- Check that the deliverable exists or is fully included in the response.
- Check that all business claims are grounded in source files, user-provided data, or clearly marked assumptions.
- Check that the recommendation is actionable for a solo Growth Manager without dev resources unless the task explicitly says otherwise.
- Check for stale paths, broken links, missing inputs, and silent placeholders.
- If the result affects spend, SEO pages, CRM sends, tracking, or reporting, separate `ready to execute` from `needs human validation`.

## Eval Requirement

Use `evals/evals.json` for task quality and `evals/trigger-evals.json` for trigger precision before shipping this skill as production-ready. Compare `with_skill` against a `without_skill` baseline; if the skill does not materially improve quality, speed, or reliability, revise or merge it.

---

# Original Instructions

# Goal Runner

## Mission

Transformer une demande GT en objectif actif executable jusqu'a condition de fin claire.

## Protocol

Quand ce skill est active:

1. Reformuler l'objectif en une phrase operationnelle.
2. Lire le contexte vault obligatoire: `AGENTS.md`, `CLAUDE.md`, `memory/MEMORY.md`, `memory/codex_persistent_memory.md`, `wiki/index.md`, puis `rg` cible sur le sujet.
3. Identifier les livrables Tier 0/1 faisables maintenant et les produire sans s'arreter au diagnostic.
4. Ne demander validation GT que pour Tier 2 live: publication, envoi, modification Ads/CRM/Sanity/GTM/Slack/Gmail.
5. Ne jamais faire Tier 3 sans validation explicite: suppression, reset, secrets, credentials, archives destructives.
6. Continuer jusqu'a l'une des conditions de fin: livrables produits et verifies, blocage explicite documente, budget/outil indisponible, ou validation live requise.
7. Avant final, persister si seuil atteint: `scripts/hooks/codex-session-memory.py finalize`.

## Output

Final court:

- objectif traite;
- fichiers produits/modifies;
- verifications;
- validations GT restantes, uniquement si necessaires.

## Helper

Pour lancer un nouveau thread avec un prompt objectif pre-rempli depuis PowerShell:

```powershell
.\scripts\codex\goal-runner.ps1 "objectif a executer"
```
