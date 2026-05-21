from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .audit import audit_many, audits_to_json, audits_to_markdown
from .scaffold import create_skill, write_eval_plan


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="skillmaker")
    sub = parser.add_subparsers(dest="command", required=True)

    audit_parser = sub.add_parser("audit", help="Audit one skill directory or a tree of skills.")
    audit_parser.add_argument("path", type=Path)
    audit_parser.add_argument("--json", type=Path, dest="json_path")
    audit_parser.add_argument("--markdown", type=Path, dest="markdown_path")

    init_parser = sub.add_parser("init", help="Create a high-rigor skill scaffold.")
    init_parser.add_argument("name")
    init_parser.add_argument("--out", type=Path, default=Path("skills"))
    init_parser.add_argument("--profile", choices=["objective", "subjective", "hybrid"], default="hybrid")
    init_parser.add_argument("--brief", type=Path)

    eval_parser = sub.add_parser("eval-plan", help="Create default output and trigger eval files.")
    eval_parser.add_argument("skill_path", type=Path)

    args = parser.parse_args(argv)

    if args.command == "audit":
        audits = audit_many(args.path)
        markdown = audits_to_markdown(audits)
        print(markdown)
        if args.json_path:
            args.json_path.write_text(audits_to_json(audits), encoding="utf-8")
        if args.markdown_path:
            args.markdown_path.write_text(markdown, encoding="utf-8")
        return 1 if any(a.status == "blocked" for a in audits) else 0

    if args.command == "init":
        brief = args.brief.read_text(encoding="utf-8") if args.brief else ""
        try:
            skill_dir = create_skill(args.name, args.out, args.profile, brief)
        except FileExistsError:
            print("Skill directory already exists.", file=sys.stderr)
            return 2
        print(f"Created {skill_dir}")
        return 0

    if args.command == "eval-plan":
        created = write_eval_plan(args.skill_path)
        if created:
            for path in created:
                print(f"Created {path}")
        else:
            print("Eval files already exist.")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
