# Audit des systemes de creation de skills

Date : 2026-05-20. Sources live verifiees : docs Claude, Agent Skills spec, repo officiel Anthropic et repos communautaires publics.

## Verdict court

Le meilleur systeme public est le `skill-creator` officiel d'Anthropic, pas le generateur natif Codex. Il est superieur parce qu'il pense en boucle d'evaluation : skill draft, runs avec/sans skill, benchmark, viewer humain, puis iteration. Mais il n'est pas suffisant pour viser le haut du marche : il reste trop permissif, trop conversationnel, et ne bloque pas assez tot les skills generiques.

Le besoin SkillMaker : transformer la creation en pipeline avec gates, score, evals de trigger, evals d'output, securite et refonte batch.

## Sources et constats officiels

- Claude presente les skills comme des dossiers charges dynamiquement avec `SKILL.md`, scripts et ressources, via progressive disclosure en trois niveaux : metadata, instructions, ressources.
- La doc Claude demande un skill focalise, des instructions claires, des exemples, des cas limites, un `SKILL.md` sous 500 lignes, et des tests avant/apres upload.
- La specification Agent Skills impose au minimum `name` et `description`, limite `name` a 64 caracteres, `description` a 1024 caracteres, et recommande de garder les references chargees a la demande.
- Les guides Agent Skills insistent sur les evals, les tests de declenchement, les negatives proches, et les scripts autoportants pour les operations fragiles.

Liens : [Claude overview](https://claude.com/docs/skills/overview), [Claude custom skills](https://claude.com/docs/skills/how-to), [Agent Skills spec](https://agentskills.io/specification), [Best practices](https://agentskills.io/skill-creation/best-practices), [Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills), [Optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions), [Using scripts](https://agentskills.io/skill-creation/using-scripts).

## Repos audites

| Repo | Skills audites | Signal fort | Faiblesse structurelle |
|---|---:|---|---|
| `anthropics/skills` | 18 | Meilleurs exemples officiels, skills document lourds avec scripts | Peu d'evals incluses dans les skills d'exemple |
| `agentskills/agentskills` | spec + validator | Reference normative et validateur | Controle surtout le format, pas la qualite d'execution |
| `daymade/claude-code-skills` | 55 | Ajoute securite, prerequis, wrapper skills, references | Certains skills sont trop longs ou non portables |
| `claude-office-skills/skills` | 137 | Large couverture de domaines | Beaucoup de skills monolithiques, sans scripts ni references |

Mesures locales sur les clones :

- Anthropic : mediane 235 lignes, 44% avec scripts, 5,6% mentionnent explicitement eval/benchmark.
- Daymade : mediane 219 lignes, 69% avec scripts, 87% avec references, mais au moins une description depasse la limite standard de 1024 caracteres.
- Office skills : mediane 435 lignes, 0% scripts/references/assets detectes, plusieurs descriptions faibles ou parsees comme `>`.

## Audit du skill-creator Claude officiel

Ce qu'il fait bien :

- Il part d'un vrai cycle : comprendre, drafter, tester, faire revoir, ameliorer.
- Il compare avec skill vs sans skill, ce qui evite de celebrer un output que le modele aurait produit seul.
- Il ajoute des schemas `evals.json`, `grading.json`, `benchmark.json`.
- Il optimise la description avec des requetes positives et negatives.
- Il separe grader, comparator et analyzer.

Ce qui manque pour un niveau superieur :

- Pas de score statique dur avant execution. On peut perdre du temps a evaluer un skill manifestement flou.
- Pas de gate obligatoire pour savoir non evident. Beaucoup de skills peuvent rester des conseils generiques.
- Le workflow demande souvent validation utilisateur trop tot. Pour un solo operator, il faut grouper et avancer par defaut.
- La qualite du trigger est traitee apres coup ; elle doit etre architectee des le brief.
- Les scripts sont recommandes mais pas forces quand une operation est fragile.
- Les champs Claude Code avances (`context: fork`, `allowed-tools`, `disable-model-invocation`) peuvent casser la portabilite Agent Skills si melanges sans decision explicite.

## Anti-patterns observes

- Mega-skill : 400-600 lignes dans `SKILL.md` sans progressive disclosure.
- Skill encyclopedique : beaucoup de theorie, peu de procedure executable.
- Description faible : dit ce que fait le skill, pas quand l'utiliser ni quand ne pas l'utiliser.
- Pas de negatives proches : le skill risque de se declencher sur des taches adjacentes.
- Pas de baseline : impossible de prouver que le skill ajoute quelque chose.
- Pas de scripts pour les taches fragiles : l'agent reinvente la meme logique a chaque run.
- Pas de validation de references : les liens internes cassent silencieusement.

## Positionnement SkillMaker

SkillMaker doit etre plus proche d'un systeme de build que d'un assistant de redaction :

1. Extraire le savoir specifique et les erreurs d'agent attendues.
2. Designer le contrat d'activation avant d'ecrire le body.
3. Decider ce qui reste en instructions, ce qui part en references, ce qui devient script.
4. Generer les evals positives, negatives et baseline.
5. Auditer statiquement.
6. Lancer les evals seulement quand le score statique passe.
7. Iterer en batch, pas au fil de l'eau.
