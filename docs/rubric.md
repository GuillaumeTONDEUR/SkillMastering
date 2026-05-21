# Rubrique qualite

Score sur 100.

| Dimension | Poids | Ce qui est attendu |
|---|---:|---|
| Trigger contract | 15 | Description claire, pushy sans etre trop large, positives et negatives proches |
| Specificite utile | 15 | Savoir non evident, conventions, cas limites, erreurs attendues |
| Workflow executable | 15 | Etapes, checkpoints, output contract, validation loop |
| Progressive disclosure | 10 | `SKILL.md` compact, references conditionnelles, pas de mega-doc |
| Scripts et determinisme | 10 | Scripts pour taches fragiles, interfaces CLI claires, erreurs utiles |
| Evals | 15 | Evals d'output, baseline, trigger evals, assertions verifiables |
| Securite | 10 | Pas de secrets, pas de chemins personnels, permissions explicites |
| Portabilite | 10 | Spec compatible, dependances declarees, references relatives |

## Gates

P0 bloque :

- `SKILL.md` absent ou frontmatter invalide.
- `name` ou `description` absent.
- Secret probable.
- References internes cassees.
- Workflow destructif ou state-changing sans validation.

P1 bloque le ship public :

- Trigger vague ou sans condition d'usage.
- `SKILL.md` trop long sans decomposition.
- Scripts presents mais non mentionnes.
- Aucune eval.
- Chemins absolus/personnels.

P2 a corriger avant industrialisation :

- Description trop courte ou trop longue pour certains clients.
- Pas de negatives proches.
- Pas de gotchas.
- Pas de fallback.
