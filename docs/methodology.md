# Methodologie SkillMaker

## Pipeline

1. Intake
   - Capturer la mission, les exemples de prompts, les outputs attendus, les contraintes, les outils disponibles et les erreurs que l'agent ferait sans skill.
   - Refuser les briefs vagues. Un skill sans cas d'usage concret devient de la decoration.

2. Prior art
   - Chercher les skills, SDK, MCP, scripts et docs officiels deja disponibles.
   - Garder les briques d'infrastructure matures, mais ne pas copier la methode publique si le domaine est competitif.

3. Architecture
   - Ecrire le trigger contract : should-trigger, should-not-trigger, mots implicites, negatives proches.
   - Choisir le niveau de controle : instruction libre, procedure, script exact.
   - Mapper `SKILL.md`, `references/`, `scripts/`, `assets/`, `evals/`.

4. Build
   - Garder `SKILL.md` court et operatoire.
   - Mettre les details volumineux en references avec conditions de lecture explicites.
   - Ajouter des scripts quand l'agent risque de reconstruire la meme logique ou de faire une erreur fragile.

5. Static gate
   - Auditer format, trigger, references, scripts, securite, portabilite, longueur et eval readiness.
   - Bloquer les P0 avant toute evaluation.

6. Evals
   - Comparer avec skill vs sans skill.
   - Tester les triggers avec positives, negatives proches et prompts ambigus.
   - Garder au moins un cas limite et un cas "utilisateur pressé avec fautes".

7. Iterate
   - Lire les traces, pas seulement l'output final.
   - Ajouter uniquement les corrections qui generalisent.
   - Quand plusieurs runs reinventent une logique, la transformer en script.

## Decision rules

- Si le skill ne contient pas de savoir non evident, ne pas ship.
- Si le skill a plus de 350 lignes sans references, refondre.
- Si le skill fait une operation fragile sans validation, ajouter un script ou une gate.
- Si le trigger n'a pas de negatives proches, l'evaluation n'est pas terminee.
- Si le skill n'ameliore pas la baseline, supprimer ou rearchitecturer.
