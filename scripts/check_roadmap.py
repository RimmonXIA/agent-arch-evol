#!/usr/bin/env python3
"""Verify registry status matches IMPLEMENTATION_ROADMAP expectations."""

import re
import sys
from pathlib import Path

from agent_arch_evol.architectures.registry import ARCH_REGISTRY

ROOT = Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "docs" / "IMPLEMENTATION_ROADMAP.md"


def main() -> int:
    text = ROADMAP.read_text(encoding="utf-8")
    errors = []
    for entry in ARCH_REGISTRY:
        row = re.search(rf"\| {entry.id} \| {entry.slug} \| (\w+) \|", text)
        if not row:
            errors.append(f"Missing roadmap row for {entry.id} {entry.slug}")
            continue
        doc_status = row.group(1)
        if doc_status != entry.status:
            errors.append(f"{entry.folder}: registry={entry.status} roadmap={doc_status}")
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print(f"OK: {len(ARCH_REGISTRY)} architectures aligned with roadmap")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
