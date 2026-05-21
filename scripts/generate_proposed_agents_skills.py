from __future__ import annotations

from collections import Counter
from pathlib import Path
import json
import re
import shutil
import sys
from textwrap import shorten

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r"C:\Users\guill\Documents\obsidian-vault\.agents\skills")
TARGET = ROOT / "proposed" / "agents-skills-v2"
REPORTS = ROOT / "reports"

sys.path.insert(0, str(ROOT))
from skillmaker.audit import audit_skill, split_frontmatter  # noqa: E402


def humanize(name: str) -> str:
    return name.replace("-", " ").strip()


def fold(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def parse_blocks(path: Path) -> tuple[dict[str, str], str, bool]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return split_frontmatter(text)


def yaml_block(name: str, description: str) -> str:
    description = fold(description)
    lines = ["---", f"name: {name}", "description: >"]
    for chunk in wrap_words(description, width=92):
        lines.append(f"  {chunk}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def wrap_words(text: str, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current: list[str] = []
    size = 0
    for word in words:
        extra = 1 if current else 0
        if size + extra + len(word) > width and current:
            lines.append(" ".join(current))
            current = [word]
            size = len(word)
        else:
            current.append(word)
            size += extra + len(word)
    if current:
        lines.append(" ".join(current))
    return lines


def improved_description(name: str, original: str) -> str:
    label = humanize(name)
    base = fold(original)
    if not base or base in {">", "|"}:
        base = f"Executes the {label} workflow for NeedHelp."
    base = shorten(base, width=520, placeholder="...")
    add = (
        f" Use when the user asks to execute, audit, generate, prioritize, or improve work "
        f"that clearly matches {label}, especially NeedHelp growth, SEO, Ads, CRM, data, "
        f"marketplace, social, Sanity, or orchestration workflows. Do not trigger for generic "
        f"definitions, unrelated one-off questions, simple factual lookups, or when another "
        f"more specific NeedHelp skill owns the task."
    )
    return shorten(base + add, width=1000, placeholder="...")


def upgrade_layer(name: str) -> str:
    label = humanize(name)
    return f"""# SkillMaker v2 Upgrade Layer

This is a proposal copy. Original instructions are preserved below; follow this compact contract first.

## Activation Contract

Use this skill when the user's request clearly needs the `{name}` workflow or asks for a concrete NeedHelp deliverable in the `{label}` domain.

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

"""


def default_task_evals(name: str, original_desc: str) -> dict:
    label = humanize(name)
    return {
        "skill_name": name,
        "evals": [
            {
                "id": 1,
                "prompt": f"J'ai besoin que tu exécutes le workflow {label} sur un cas NeedHelp réaliste. Donne-moi directement l'output actionnable, pas un plan.",
                "expected_output": "A concrete deliverable aligned with the skill workflow, with assumptions and validation status.",
                "files": [],
                "expectations": [
                    "The answer executes the workflow instead of explaining it.",
                    "The output is usable by a solo Growth Manager.",
                    "The final section states validation performed and remaining blockers.",
                ],
            },
            {
                "id": 2,
                "prompt": f"Cas ambigu: j'ai des données / notes partielles et je veux avancer sur {label} sans faire 10 allers-retours. Priorise et batch les actions.",
                "expected_output": "A batched recommendation with explicit assumptions and no unnecessary intermediate questions.",
                "files": [],
                "expectations": [
                    "The answer batches actions by priority.",
                    "The answer identifies missing inputs without blocking if reasonable assumptions are possible.",
                    "The answer avoids generic theory.",
                ],
            },
            {
                "id": 3,
                "prompt": f"Vérifie si ce que tu proposes pour {label} est vraiment prêt à exécuter ou s'il faut validation humaine.",
                "expected_output": "A validation-focused output separating ready-to-run items from items needing human validation.",
                "files": [],
                "expectations": [
                    "The answer separates ready-to-execute and needs-validation actions.",
                    "The answer flags spend, SEO, CRM, tracking, or reporting risks when relevant.",
                ],
            },
        ],
        "source_description": shorten(fold(original_desc), width=500, placeholder="..."),
    }


def default_trigger_evals(name: str) -> list[dict[str, object]]:
    label = humanize(name)
    return [
        {
            "query": f"Peux-tu faire le workflow {label} complet pour NeedHelp et me sortir les actions prêtes à utiliser ?",
            "should_trigger": True,
            "reason": "Direct execution request.",
        },
        {
            "query": f"J'ai un cas NeedHelp proche de {label}, je veux une décision actionnable et pas de théorie.",
            "should_trigger": True,
            "reason": "NeedHelp domain workflow with actionability requirement.",
        },
        {
            "query": "Explique-moi en général ce qu'est un bon skill Claude/Codex.",
            "should_trigger": False,
            "reason": "Generic education, not this workflow.",
        },
        {
            "query": "Quelle est la date d'aujourd'hui ?",
            "should_trigger": False,
            "reason": "Simple factual lookup.",
        },
        {
            "query": "Fais-moi une recommandation marketing générique sans contexte NeedHelp.",
            "should_trigger": False,
            "reason": "Generic advice, no specific workflow.",
        },
    ]


def review_doc(name: str, audit_before, meta: dict[str, str]) -> str:
    counts = Counter(f.severity for f in audit_before.findings)
    lines = [
        f"# SkillMaker Review - {name}",
        "",
        "This file documents the proposed v2 direction for this duplicated skill.",
        "",
        f"- Original score: {audit_before.score}/100",
        f"- Original status: {audit_before.status}",
        f"- Findings: P0={counts['P0']}, P1={counts['P1']}, P2={counts['P2']}",
        "",
        "## Main Changes Proposed",
        "",
        "- Add a compact SkillMaker v2 contract at the top of `SKILL.md`.",
        "- Normalize frontmatter to portable `name` + `description` fields.",
        "- Move non-standard frontmatter into this review file for traceability.",
        "- Add task evals and trigger evals.",
        "- Add an explicit validation gate focused on solo Growth Manager execution.",
        "",
        "## Original Findings",
        "",
    ]
    if audit_before.findings:
        for finding in audit_before.findings:
            lines.append(f"- **{finding.severity} `{finding.code}`**: {finding.message} Correction: {finding.suggestion}")
    else:
        lines.append("- No static findings.")
    nonstandard = {k: v for k, v in meta.items() if k not in {"name", "description"}}
    if nonstandard:
        lines.extend(["", "## Migrated Non-Standard Frontmatter", "", "```json"])
        lines.append(json.dumps(nonstandard, indent=2, ensure_ascii=False))
        lines.append("```")
    lines.extend(
        [
            "",
            "## Next Human Decisions",
            "",
            "1. Decide whether this skill should remain standalone or be merged into a domain specialist.",
            "2. Replace generic eval prompts with 3 real prompts from past NeedHelp work.",
            "3. Add near-miss negative trigger cases against sibling skills.",
            "4. Split heavy vault context into `references/` if `SKILL.md` stays above 350 lines.",
        ]
    )
    return "\n".join(lines) + "\n"


def write_orchestrator_recommendation(skill_names: list[str]) -> None:
    path = ROOT / "proposed" / "orchestrator" / "ORCHESTRATOR_RECOMMENDATION.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    content = f"""# Orchestrateur / Agent Master - Recommandation SkillMaker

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

{chr(10).join(f'- `{name}`' for name in sorted(skill_names))}
"""
    path.write_text(content, encoding="utf-8")


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Source not found: {SOURCE}")
    if TARGET.exists():
        shutil.rmtree(TARGET)
    TARGET.mkdir(parents=True)
    REPORTS.mkdir(exist_ok=True)

    manifest = []
    skill_names: list[str] = []

    for source_skill in sorted(SOURCE.iterdir()):
        if not source_skill.is_dir() or not (source_skill / "SKILL.md").exists():
            continue
        name = source_skill.name
        target_skill = TARGET / name
        shutil.copytree(source_skill, target_skill)

        meta, body, _ = parse_blocks(source_skill / "SKILL.md")
        skill_name = meta.get("name", name).strip() or name
        skill_names.append(skill_name)
        audit_before = audit_skill(source_skill)

        new_md = yaml_block(skill_name, improved_description(skill_name, meta.get("description", "")))
        new_md += upgrade_layer(skill_name)
        new_md += "# Original Instructions\n\n"
        new_md += body.strip() + "\n"
        (target_skill / "SKILL.md").write_text(new_md, encoding="utf-8")

        refs = target_skill / "references"
        refs.mkdir(exist_ok=True)
        (refs / "skillmaker-review.md").write_text(review_doc(skill_name, audit_before, meta), encoding="utf-8")

        evals = target_skill / "evals"
        evals.mkdir(exist_ok=True)
        (evals / "evals.json").write_text(json.dumps(default_task_evals(skill_name, meta.get("description", "")), indent=2, ensure_ascii=False), encoding="utf-8")
        (evals / "trigger-evals.json").write_text(json.dumps(default_trigger_evals(skill_name), indent=2, ensure_ascii=False), encoding="utf-8")

        audit_after = audit_skill(target_skill)
        manifest.append(
            {
                "skill": skill_name,
                "folder": name,
                "original_score": audit_before.score,
                "proposed_score": audit_after.score,
                "original_status": audit_before.status,
                "proposed_status": audit_after.status,
                "original_findings": len(audit_before.findings),
                "proposed_findings": len(audit_after.findings),
            }
        )

    write_orchestrator_recommendation(skill_names)

    (TARGET / "MANIFEST.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    lines = [
        "# Proposed Agents Skills v2 Manifest",
        "",
        f"Source: `{SOURCE}`",
        f"Target: `{TARGET}`",
        "",
        "| Skill | Original | Proposed | Status | Findings |",
        "|---|---:|---:|---|---:|",
    ]
    for row in sorted(manifest, key=lambda x: (x["proposed_score"], x["skill"])):
        lines.append(
            f"| `{row['skill']}` | {row['original_score']} | {row['proposed_score']} | "
            f"{row['original_status']} -> {row['proposed_status']} | "
            f"{row['original_findings']} -> {row['proposed_findings']} |"
        )
    (REPORTS / "agents-skills-v2-manifest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Generated {len(manifest)} proposed skills in {TARGET}")
    print(f"Manifest: {REPORTS / 'agents-skills-v2-manifest.md'}")
    print(f"Orchestrator recommendation: {ROOT / 'proposed' / 'orchestrator' / 'ORCHESTRATOR_RECOMMENDATION.md'}")


if __name__ == "__main__":
    main()
