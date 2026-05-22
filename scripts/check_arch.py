#!/usr/bin/env python3
"""Lint architecture README files for the six-question checklist headings."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH_DIR = ROOT / "src" / "agent_arch_evol" / "architectures"

REQUIRED_HEADINGS = [
    "Six questions",
    "What problem does it solve",
    "What is the State",
    "What is the topology",
    "How does the Router work",
    "What are the failure modes",
    "When to upgrade",
    "Agno primitives",
    "Evaluators",
]


def check_readme(path: Path) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8").lower()
    for heading in REQUIRED_HEADINGS:
        if heading.lower() not in text:
            errors.append(f"{path.parent.name}: missing '{heading}'")
    return errors


def main() -> int:
    errors: list[str] = []
    for readme in sorted(ARCH_DIR.glob("*/README.md")):
        if readme.parent.name == "_template":
            continue
        errors.extend(check_readme(readme))
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print(f"OK: {len(list(ARCH_DIR.glob('*/README.md'))) - 1} architecture READMEs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
