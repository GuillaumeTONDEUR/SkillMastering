from __future__ import annotations

from pathlib import Path
import json
import re


def normalize_name(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    slug = re.sub(r"-+", "-", slug)
    if not slug:
        raise ValueError("Skill name cannot be empty after normalization.")
    return slug[:64].strip("-")


def create_skill(name: str, out_dir: Path, profile: str = "hybrid", brief: str = "") -> Path:
    skill_name = normalize_name(name)
    skill_dir = out_dir / skill_name
    skill_dir.mkdir(parents=True, exist_ok=False)
    (skill_dir / "references").mkdir()
    (skill_dir / "evals").mkdir()

    (skill_dir / "SKILL.md").write_text(skill_template(skill_name, profile, bool(brief)), encoding="utf-8")
    source_intake = source_intake_from_brief(brief) if brief else source_intake_template()
    (skill_dir / "references" / "source-intake.md").write_text(source_intake, encoding="utf-8")
    (skill_dir / "references" / "quality-contract.md").write_text(quality_contract_template(), encoding="utf-8")
    (skill_dir / "evals" / "evals.json").write_text(json.dumps(default_evals(skill_name), indent=2), encoding="utf-8")
    (skill_dir / "evals" / "trigger-evals.json").write_text(json.dumps(default_trigger_evals(skill_name), indent=2), encoding="utf-8")
    return skill_dir


def skill_template(name: str, profile: str, has_brief: bool) -> str:
    brief_note = "A source brief has been copied to `references/source-intake.md`; read it before executing." if has_brief else "Read `references/source-intake.md` first if the user provided source material or examples."
    return f"""---
name: {name}
description: Use this skill when the user wants the `{name}` workflow executed, improved, tested, or turned into repeatable agent behavior. Trigger for realistic task requests, workflow capture, quality evaluation, or when the user describes outcomes this skill is designed to produce. Do not trigger for unrelated one-off questions or generic advice that does not need this workflow.
---

# {name}

## Mission

Execute the `{name}` workflow with higher reliability than a baseline agent by using the source material, constraints, validation gates, and output contract below.

{brief_note}

## Operating Workflow

Copy this checklist into your working state and update it as you proceed:

- [ ] Confirm the task matches the trigger contract.
- [ ] Read `references/source-intake.md` for domain facts, examples, and known mistakes.
- [ ] Choose the shortest path that satisfies the output contract.
- [ ] Execute the workflow in batches rather than asking for step-by-step confirmation.
- [ ] Validate the output against `references/quality-contract.md`.
- [ ] Report only the useful result, blockers, and verification status.

## Trigger Contract

Use this skill for:

- Requests that need the `{name}` workflow, not generic discussion.
- Tasks with repeatable inputs, outputs, or evaluation criteria.
- Prompts where the user expects the full execution path, not a plan.

Do not use this skill for:

- Simple factual questions.
- Tasks where another more specific skill clearly owns the workflow.
- Requests that lack enough source material to execute and only need clarification.

## Resource Map

- `references/source-intake.md`: read when you need the concrete business/domain facts, sample prompts, examples, or anti-patterns.
- `references/quality-contract.md`: read before finalizing any output or when deciding whether a result is good enough.
- `evals/evals.json`: task evals for with-skill vs baseline testing.
- `evals/trigger-evals.json`: should-trigger and should-not-trigger prompts for description tuning.

## Validation Gate

Before final output:

1. Check that the requested deliverable was actually produced.
2. Check that the output follows `references/quality-contract.md`.
3. Check for unsupported assumptions, stale facts, missing files, and hidden dependencies.
4. If validation fails, fix the issue once in batch; then report the remaining blocker if it still fails.

## Output Contract

Return:

- The deliverable or exact file path created.
- The main decisions made.
- Verification performed.
- Any blocker that prevents reliable completion.

Avoid:

- Long theory.
- Unrequested implementation options.
- Asking the user to perform intermediate work unless execution is impossible without it.

## Gotchas

- A skill only adds value if it changes execution quality versus baseline.
- Keep details out of `SKILL.md` unless they must be loaded on every run.
- Convert repeated fragile logic into scripts rather than prose.
- Do not overfit to the first eval prompts; every change must generalize.

## Eval Mode

When asked to test or improve this skill:

1. Run the prompts in `evals/evals.json` with the skill and without the skill.
2. Grade against the expected output and quality contract.
3. Run `evals/trigger-evals.json` to check trigger precision and recall.
4. Improve the smallest part that explains the failure.
"""


def source_intake_template() -> str:
    return """# Source Intake

## Real Prompts

1. Replace with a realistic prompt, including user context and imperfections.
2. Replace with a prompt that names the domain explicitly.
3. Replace with an ambiguous prompt that should still trigger.

## Domain Facts

- Add facts the model would not reliably know.
- Add tool constraints, data sources, schemas, brand rules, or workflow defaults.

## Agent Mistakes To Prevent

- Add mistakes observed in real runs.
- Add wrong defaults or common overreach.

## Near Misses

- Add tasks that sound related but should not use this skill.
"""


def source_intake_from_brief(brief: str) -> str:
    return f"""# Source Intake

This file was created from the brief passed to `skillmaker init --brief`.

## Brief

{brief.strip()}

## Extraction TODO

- Convert real prompts into `evals/evals.json`.
- Convert near misses into `evals/trigger-evals.json`.
- Move operational rules into `references/quality-contract.md` when they become acceptance criteria.
"""


def quality_contract_template() -> str:
    return """# Quality Contract

## Must Pass

- The output directly satisfies the user request.
- The process uses the shortest reliable path.
- Claims are grounded in available source material or explicitly marked as assumptions.
- The result is formatted for immediate use.

## Should Fail

- Generic advice without executing the workflow.
- Hidden assumptions presented as facts.
- Output that cannot be verified.
- Excessive theory when the user asked for execution.

## Review Questions

1. Would a baseline agent likely produce the same result without this skill?
2. Did the skill prevent a known mistake?
3. Is any repeated fragile logic still written as prose instead of a script?
"""


def default_evals(skill_name: str) -> dict:
    return {
        "skill_name": skill_name,
        "evals": [
            {
                "id": 1,
                "prompt": f"Use the {skill_name} workflow on a realistic simple case. Replace this with a real user prompt.",
                "expected_output": "A complete deliverable that follows references/quality-contract.md.",
                "files": [],
                "expectations": [
                    "The output follows the requested format.",
                    "The answer uses at least one non-obvious rule from source-intake.md.",
                    "The final response includes verification performed.",
                ],
            },
            {
                "id": 2,
                "prompt": "Replace with a messy, typo-filled prompt that should still trigger the skill.",
                "expected_output": "The workflow still executes without requiring step-by-step user guidance.",
                "files": [],
                "expectations": [
                    "The agent does not ask unnecessary intermediate questions.",
                    "The output handles ambiguity explicitly.",
                ],
            },
            {
                "id": 3,
                "prompt": "Replace with an edge case or near-failure mode.",
                "expected_output": "The output either passes validation or reports a concrete blocker.",
                "files": [],
                "expectations": [
                    "The answer identifies the blocker or validates the result.",
                    "The answer avoids unsupported claims.",
                ],
            },
        ],
    }


def default_trigger_evals(skill_name: str) -> list[dict[str, object]]:
    return [
        {
            "query": f"I need the full {skill_name} workflow done on this messy case, not just a plan.",
            "should_trigger": True,
            "reason": "Direct workflow request.",
        },
        {
            "query": "Can you give me generic advice on how skills work?",
            "should_trigger": False,
            "reason": "Generic education, no workflow execution.",
        },
        {
            "query": "I have a rough example and want to turn the process into repeatable agent behavior.",
            "should_trigger": True,
            "reason": "Workflow capture intent.",
        },
        {
            "query": "What's the current date?",
            "should_trigger": False,
            "reason": "Simple factual request.",
        },
    ]


def write_eval_plan(skill_dir: Path) -> list[Path]:
    skill_name = skill_dir.name
    evals = skill_dir / "evals"
    evals.mkdir(exist_ok=True)
    created: list[Path] = []
    targets = {
        evals / "evals.json": default_evals(skill_name),
        evals / "trigger-evals.json": default_trigger_evals(skill_name),
    }
    for path, data in targets.items():
        if not path.exists():
            path.write_text(json.dumps(data, indent=2), encoding="utf-8")
            created.append(path)
    return created
