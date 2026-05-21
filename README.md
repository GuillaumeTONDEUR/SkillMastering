# SkillMaker

SkillMaker est un kit local pour creer, auditer et durcir des Agent Skills au niveau production. Il part du constat inverse des generateurs faibles : un bon skill n'est pas un `SKILL.md` bien ecrit, c'est un workflow compressé, testable, portable, et meilleur qu'un agent sans skill.

## Usage rapide

```powershell
python -m skillmaker.cli init growth-seo-auditor --out .\skills --profile hybrid
python -m skillmaker.cli audit .\skills\growth-seo-auditor --markdown .\audit.md
python -m skillmaker.cli eval-plan .\skills\growth-seo-auditor
```

Commandes :

- `init` cree un scaffold de skill avec contrat d'activation, workflow, gotchas, references et evals de depart.
- `audit` score un ou plusieurs skills, signale les blocages, et propose des corrections batch.
- `eval-plan` genere des tests de tache et des tests de declenchement pour comparer avec/sans skill.

## Ce qui est different

Le systeme Claude officiel est la meilleure reference publique : il force une boucle avec/sans skill, benchmark, viewer humain et optimisation de description. Ses limites restent nettes : trop de decisions peuvent etre sautees, la validation statique est faible, et le niveau de qualite n'est pas impose comme un contrat avant generation.

SkillMaker ajoute une couche plus dure :

- un score qualite sur 100 avant de lancer des evals couteuses ;
- des gates bloquantes pour trigger flou, frontmatter invalide, references cassees, secrets et workflows non verifiables ;
- un contrat de creation qui separe trigger, execution, ressources, scripts et evals ;
- des templates d'evaluation des triggers, pas seulement de l'output ;
- une posture anti-skill generique : si le skill n'encode pas de savoir non evident ou de procedure fragile, il doit etre refondu.

## Audit effectue

Voir [docs/audit.md](docs/audit.md). Repos compares :

- [anthropics/skills](https://github.com/anthropics/skills)
- [agentskills/agentskills](https://github.com/agentskills/agentskills)
- [daymade/claude-code-skills](https://github.com/daymade/claude-code-skills)
- [claude-office-skills/skills](https://github.com/claude-office-skills/skills)

Sources de specification : [Claude Skills overview](https://claude.com/docs/skills/overview), [Creating custom skills](https://claude.com/docs/skills/how-to), [Agent Skills specification](https://agentskills.io/specification), [Best practices](https://agentskills.io/skill-creation/best-practices), [Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills), [Optimizing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).

## Seuils

- `90+` : candidat ship.
- `75-89` : beta interne, evals necessaires.
- `<75` : refonte avant usage.
- Toute finding `P0` bloque packaging et distribution.
