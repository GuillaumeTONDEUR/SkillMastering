from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import json
import re
from typing import Any


STANDARD_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}

CLAUDE_CODE_FIELDS = {
    "context",
    "agent",
    "disable-model-invocation",
    "user-invocable",
    "model",
    "argument-hint",
    "hooks",
}

SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"),
    re.compile(r"sk-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9\-]{20,}"),
]

ABSOLUTE_PATH_PATTERNS = [
    re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+"),
    re.compile(r"/Users/[^/\s]+"),
    re.compile(r"/home/[^/\s]+"),
]

GENERIC_FILLER = [
    "best practices",
    "handle errors appropriately",
    "as needed",
    "where applicable",
    "ensure quality",
    "comprehensive",
]


@dataclass
class Finding:
    severity: str
    code: str
    message: str
    suggestion: str
    path: str


@dataclass
class SkillAudit:
    path: str
    name: str
    score: int
    status: str
    category_scores: dict[str, int]
    metrics: dict[str, Any]
    findings: list[Finding]

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["findings"] = [asdict(f) for f in self.findings]
        return data


def discover_skill_dirs(root: Path) -> list[Path]:
    root = root.resolve()
    if (root / "SKILL.md").exists():
        return [root]

    dirs: list[Path] = []
    for skill_md in root.rglob("SKILL.md"):
        parts = set(skill_md.parts)
        if ".git" in parts or ".research" in parts:
            continue
        dirs.append(skill_md.parent)
    return sorted(set(dirs))


def split_frontmatter(text: str) -> tuple[dict[str, str], str, bool]:
    if not text.startswith("---"):
        return {}, text, False
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n?", text, flags=re.S)
    if not match:
        return {}, text, False
    return parse_frontmatter(match.group(1)), text[match.end() :], True


def parse_frontmatter(block: str) -> dict[str, str]:
    data: dict[str, str] = {}
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#") or line[:1].isspace():
            i += 1
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not match:
            i += 1
            continue
        key, raw_value = match.group(1), match.group(2).strip()
        if raw_value in {"|", ">"} or raw_value == "":
            style = raw_value
            collected: list[str] = []
            i += 1
            while i < len(lines):
                candidate = lines[i]
                if candidate and not candidate[:1].isspace() and re.match(r"^[A-Za-z0-9_-]+:", candidate):
                    break
                collected.append(candidate.strip())
                i += 1
            if style == ">":
                data[key] = " ".join(x for x in collected if x)
            else:
                data[key] = "\n".join(collected).strip()
            continue
        data[key] = raw_value.strip().strip('"').strip("'")
        i += 1
    return data


def audit_many(root: Path) -> list[SkillAudit]:
    skill_dirs = discover_skill_dirs(root)
    if not skill_dirs:
        return [audit_missing(root)]
    return [audit_skill(path) for path in skill_dirs]


def audit_missing(path: Path) -> SkillAudit:
    finding = Finding(
        severity="P0",
        code="missing-skill-md",
        message="No SKILL.md found.",
        suggestion="Run `skillmaker init <name>` or point audit at a skill directory.",
        path=str(path),
    )
    return SkillAudit(str(path), "", 0, "blocked", {}, {}, [finding])


def audit_skill(skill_dir: Path) -> SkillAudit:
    findings: list[Finding] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return audit_missing(skill_dir)

    text = skill_md.read_text(encoding="utf-8", errors="replace")
    metadata, body, has_frontmatter = split_frontmatter(text)
    name = metadata.get("name", "")
    description = metadata.get("description", "")

    metrics = collect_metrics(skill_dir, text, body, description)

    add_format_findings(skill_dir, metadata, has_frontmatter, findings)
    add_trigger_findings(skill_dir, description, body, findings)
    add_structure_findings(skill_dir, body, metrics, findings)
    add_resource_findings(skill_dir, body, findings)
    add_eval_findings(skill_dir, body, findings)
    add_security_findings(skill_dir, text, metadata, findings)

    category_scores = score_categories(metrics, metadata, body, findings)
    score = round(sum(category_scores.values()))
    status = classify(score, findings)

    return SkillAudit(
        path=str(skill_dir),
        name=name or skill_dir.name,
        score=score,
        status=status,
        category_scores=category_scores,
        metrics=metrics,
        findings=findings,
    )


def collect_metrics(skill_dir: Path, text: str, body: str, description: str) -> dict[str, Any]:
    scripts = [p for p in (skill_dir / "scripts").glob("**/*") if p.is_file()] if (skill_dir / "scripts").exists() else []
    references = [p for p in (skill_dir / "references").glob("**/*") if p.is_file()] if (skill_dir / "references").exists() else []
    evals_dir = skill_dir / "evals"
    return {
        "total_lines": text.count("\n") + 1,
        "body_lines": body.count("\n") + 1,
        "description_chars": len(description),
        "has_scripts": bool(scripts),
        "script_count": len(scripts),
        "has_references": bool(references),
        "reference_count": len(references),
        "has_assets": (skill_dir / "assets").exists(),
        "has_evals": evals_dir.exists(),
        "has_evals_json": (evals_dir / "evals.json").exists(),
        "has_trigger_evals": (evals_dir / "trigger-evals.json").exists(),
        "mentions_scripts": "scripts/" in body or "scripts\\" in body,
        "mentions_references": "references/" in body or "references\\" in body,
        "mentions_validation": bool(re.search(r"\b(validate|validation|verify|verification|check)\b", body, re.I)),
        "mentions_gotchas": bool(re.search(r"\b(gotchas?|edge cases?|pitfalls?|common issues|failure modes?)\b", body, re.I)),
        "mentions_baseline": bool(re.search(r"\b(baseline|without[- ]skill|with[- ]skill)\b", body, re.I)),
        "numbered_steps": len(re.findall(r"(?m)^\s*\d+\.\s+", body)),
        "checklist_items": len(re.findall(r"(?m)^\s*-\s+\[[ xX]\]\s+", body)),
        "code_blocks": body.count("```"),
        "generic_filler_hits": [p for p in GENERIC_FILLER if p.lower() in body.lower()],
    }


def add_format_findings(skill_dir: Path, metadata: dict[str, str], has_frontmatter: bool, findings: list[Finding]) -> None:
    if not has_frontmatter:
        findings.append(Finding("P0", "missing-frontmatter", "SKILL.md has no YAML frontmatter.", "Add `---`, `name`, and `description` at the top.", str(skill_dir / "SKILL.md")))
        return

    name = metadata.get("name", "")
    description = metadata.get("description", "")

    if not name:
        findings.append(Finding("P0", "missing-name", "Frontmatter is missing `name`.", "Add a lowercase hyphenated name matching the folder.", str(skill_dir / "SKILL.md")))
    elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        findings.append(Finding("P1", "nonportable-name", f"`name` is not portable ASCII hyphen-case: {name}", "Use lowercase letters, digits, and single hyphens.", str(skill_dir / "SKILL.md")))
    elif name != skill_dir.name:
        findings.append(Finding("P1", "name-dir-mismatch", f"`name` ({name}) does not match directory ({skill_dir.name}).", "Rename the folder or update frontmatter.", str(skill_dir / "SKILL.md")))

    if not description:
        findings.append(Finding("P0", "missing-description", "Frontmatter is missing `description`.", "Describe what the skill does and when to use it.", str(skill_dir / "SKILL.md")))
    elif len(description) > 1024:
        findings.append(Finding("P1", "description-too-long", f"Description has {len(description)} chars; Agent Skills spec limit is 1024.", "Compress the trigger contract and move details to the body.", str(skill_dir / "SKILL.md")))
    elif len(description) < 80:
        findings.append(Finding("P2", "description-too-short", "Description is probably too short to trigger reliably.", "Include user intents, contexts, and near-domain keywords.", str(skill_dir / "SKILL.md")))

    extra = set(metadata) - STANDARD_FIELDS - CLAUDE_CODE_FIELDS
    if extra:
        findings.append(Finding("P2", "nonstandard-frontmatter", f"Non-standard frontmatter fields: {', '.join(sorted(extra))}.", "Keep only standard fields unless the target client requires these.", str(skill_dir / "SKILL.md")))


def add_trigger_findings(skill_dir: Path, description: str, body: str, findings: list[Finding]) -> None:
    trigger_language = re.search(r"\b(use when|trigger|whenever|any time|when the user|do not trigger)\b", description, re.I)
    if description and not trigger_language:
        findings.append(Finding("P1", "weak-trigger-contract", "Description does not clearly say when to use the skill.", "Rewrite the description with `Use when...` contexts and near-miss exclusions.", str(skill_dir / "SKILL.md")))

    if description and not re.search(r"\b(do not trigger|don't trigger|should not|not when)\b", description + "\n" + body, re.I):
        findings.append(Finding("P2", "missing-negative-triggers", "No near-miss or should-not-trigger guidance detected.", "Add negative trigger cases to the description or evals.", str(skill_dir / "SKILL.md")))


def add_structure_findings(skill_dir: Path, body: str, metrics: dict[str, Any], findings: list[Finding]) -> None:
    if metrics["body_lines"] > 500:
        findings.append(Finding("P1", "skill-md-too-long", f"Body has {metrics['body_lines']} lines.", "Move detail into focused files under `references/`.", str(skill_dir / "SKILL.md")))
    elif metrics["body_lines"] > 350 and not metrics["has_references"]:
        findings.append(Finding("P1", "long-without-disclosure", "Long SKILL.md without references directory.", "Split examples, schemas, and deep reference material out of the main file.", str(skill_dir / "SKILL.md")))

    if metrics["numbered_steps"] + metrics["checklist_items"] < 3:
        findings.append(Finding("P1", "no-operating-workflow", "No clear stepwise workflow detected.", "Add a concise operating checklist with validation gates.", str(skill_dir / "SKILL.md")))

    if not metrics["mentions_validation"]:
        findings.append(Finding("P1", "no-validation-loop", "No validation or verification loop detected.", "Add a `Validation Gate` section before final output.", str(skill_dir / "SKILL.md")))

    if metrics["generic_filler_hits"]:
        findings.append(Finding("P2", "generic-filler", f"Generic filler detected: {', '.join(metrics['generic_filler_hits'])}.", "Replace generic advice with concrete project-specific procedure.", str(skill_dir / "SKILL.md")))


def add_resource_findings(skill_dir: Path, body: str, findings: list[Finding]) -> None:
    if (skill_dir / "scripts").exists() and not re.search(r"scripts[/\\]", body):
        findings.append(Finding("P1", "unreferenced-scripts", "`scripts/` exists but SKILL.md does not reference it.", "List each script, when to run it, and expected output.", str(skill_dir / "SKILL.md")))

    if (skill_dir / "references").exists() and not re.search(r"references[/\\]", body):
        findings.append(Finding("P1", "unreferenced-references", "`references/` exists but SKILL.md does not reference it.", "Tell the agent exactly when to read each reference file.", str(skill_dir / "SKILL.md")))

    for target in markdown_links(body):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if clean and not (skill_dir / clean).exists():
            findings.append(Finding("P0", "broken-reference", f"Referenced file does not exist: {target}", "Create the file or fix the relative link.", str(skill_dir / "SKILL.md")))

    for script in (skill_dir / "scripts").glob("*.py") if (skill_dir / "scripts").exists() else []:
        if script.name == "__init__.py":
            continue
        direct_ref = f"scripts/{script.name}" in body or f"scripts\\{script.name}" in body
        if not direct_ref:
            continue
        content = script.read_text(encoding="utf-8", errors="replace")
        if "argparse" not in content and "--help" not in content:
            findings.append(Finding("P2", "script-no-cli-help", f"Python script lacks obvious CLI/help interface: {script.name}", "Add argparse with useful errors and examples.", str(script)))


def add_eval_findings(skill_dir: Path, body: str, findings: list[Finding]) -> None:
    evals_dir = skill_dir / "evals"
    if not (evals_dir / "evals.json").exists():
        findings.append(Finding("P1", "missing-output-evals", "No `evals/evals.json` found.", "Add 2-5 realistic task evals before relying on the skill.", str(skill_dir)))
    if not (evals_dir / "trigger-evals.json").exists():
        findings.append(Finding("P2", "missing-trigger-evals", "No `evals/trigger-evals.json` found.", "Add should-trigger and should-not-trigger prompts.", str(skill_dir)))
    if not re.search(r"\b(without[- ]skill|baseline|old_skill)\b", body, re.I):
        findings.append(Finding("P2", "no-baseline-mention", "No baseline comparison guidance detected.", "Compare outputs with skill vs without skill or previous version.", str(skill_dir / "SKILL.md")))


def add_security_findings(skill_dir: Path, text: str, metadata: dict[str, str], findings: list[Finding]) -> None:
    for pattern in SECRET_PATTERNS:
        if pattern.search(text):
            findings.append(Finding("P0", "possible-secret", "Possible secret or token detected.", "Remove secrets and load credentials from the user environment.", str(skill_dir / "SKILL.md")))
            break

    for pattern in ABSOLUTE_PATH_PATTERNS:
        if pattern.search(text):
            findings.append(Finding("P1", "absolute-personal-path", "Personal absolute path detected.", "Use relative paths from the skill root or placeholders.", str(skill_dir / "SKILL.md")))
            break

    allowed = metadata.get("allowed-tools", "")
    if "Bash(*)" in allowed or "Bash(*" in allowed:
        findings.append(Finding("P1", "broad-allowed-tools", "`allowed-tools` appears overly broad.", "Prefer narrow command patterns or omit the field.", str(skill_dir / "SKILL.md")))


def markdown_links(body: str) -> list[str]:
    return [m.group(1).strip() for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", body)]


def score_categories(metrics: dict[str, Any], metadata: dict[str, str], body: str, findings: list[Finding]) -> dict[str, int]:
    description = metadata.get("description", "")
    score = {
        "trigger_contract": 0,
        "specificity": 0,
        "workflow": 0,
        "progressive_disclosure": 0,
        "scripts": 0,
        "evals": 0,
        "security": 0,
        "portability": 0,
    }

    if description:
        score["trigger_contract"] += 5
    if re.search(r"\b(use when|trigger|whenever|any time|when the user)\b", description, re.I):
        score["trigger_contract"] += 6
    if re.search(r"\b(do not trigger|should not|not when)\b", description + "\n" + body, re.I):
        score["trigger_contract"] += 4

    if metrics["mentions_gotchas"]:
        score["specificity"] += 5
    if metrics["generic_filler_hits"]:
        score["specificity"] += 2
    else:
        score["specificity"] += 4
    if re.search(r"\b(schema|api|format|convention|edge case|fallback|known issue|source of truth)\b", body, re.I):
        score["specificity"] += 6

    if metrics["numbered_steps"] >= 3 or metrics["checklist_items"] >= 3:
        score["workflow"] += 6
    if metrics["mentions_validation"]:
        score["workflow"] += 5
    if re.search(r"\b(output contract|report structure|deliverable|final answer)\b", body, re.I):
        score["workflow"] += 4

    if metrics["body_lines"] <= 350:
        score["progressive_disclosure"] += 5
    elif metrics["body_lines"] <= 500:
        score["progressive_disclosure"] += 3
    if not metrics["has_references"] or metrics["mentions_references"]:
        score["progressive_disclosure"] += 5

    if metrics["has_scripts"]:
        score["scripts"] += 5
        if metrics["mentions_scripts"]:
            score["scripts"] += 3
        if re.search(r"\b(argparse|--help|structured output|json)\b", body, re.I):
            score["scripts"] += 2
    else:
        score["scripts"] += 4

    if metrics["has_evals_json"]:
        score["evals"] += 7
    if metrics["has_trigger_evals"]:
        score["evals"] += 4
    if metrics["mentions_baseline"]:
        score["evals"] += 4

    p0 = any(f.severity == "P0" for f in findings)
    p1_security = any(f.code in {"possible-secret", "absolute-personal-path", "broad-allowed-tools"} for f in findings)
    score["security"] = 0 if p0 else 6
    if not p1_security:
        score["security"] += 4

    if not any(f.code in {"nonportable-name", "nonstandard-frontmatter", "absolute-personal-path"} for f in findings):
        score["portability"] += 7
    if len(description) <= 1024 and metadata.get("name"):
        score["portability"] += 3

    weights = {
        "trigger_contract": 15,
        "specificity": 15,
        "workflow": 15,
        "progressive_disclosure": 10,
        "scripts": 10,
        "evals": 15,
        "security": 10,
        "portability": 10,
    }
    return {key: min(weights[key], value) for key, value in score.items()}


def classify(score: int, findings: list[Finding]) -> str:
    if any(f.severity == "P0" for f in findings):
        return "blocked"
    if score >= 90 and not any(f.severity == "P1" for f in findings):
        return "ship_candidate"
    if score >= 75:
        return "internal_beta"
    return "revise"


def audits_to_json(audits: list[SkillAudit]) -> str:
    return json.dumps([audit.to_dict() for audit in audits], indent=2, ensure_ascii=False)


def audits_to_markdown(audits: list[SkillAudit]) -> str:
    lines = ["# SkillMaker Audit", ""]
    lines.append("| Skill | Score | Status | P0 | P1 | P2 |")
    lines.append("|---|---:|---|---:|---:|---:|")
    for audit in audits:
        counts = {
            severity: sum(1 for finding in audit.findings if finding.severity == severity)
            for severity in ("P0", "P1", "P2")
        }
        lines.append(f"| `{audit.name}` | {audit.score} | {audit.status} | {counts['P0']} | {counts['P1']} | {counts['P2']} |")
    for audit in audits:
        lines.extend(["", f"## {audit.name}", "", f"Path: `{audit.path}`", ""])
        lines.append("Category scores:")
        for name, value in audit.category_scores.items():
            lines.append(f"- `{name}`: {value}")
        if audit.findings:
            lines.extend(["", "Findings:"])
            for finding in audit.findings:
                lines.append(f"- **{finding.severity} {finding.code}**: {finding.message} Fix: {finding.suggestion}")
        else:
            lines.append("")
            lines.append("No findings.")
    return "\n".join(lines) + "\n"
