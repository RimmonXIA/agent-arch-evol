"""Entry point for 13_ensemble."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "13"
ARCH_NAME = "ensemble"
PRIMITIVES = ["Workflow", "Parallel"]
_MODULE = "agent_arch_evol.architectures.13_ensemble.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    views = ss.get("views", {})
    return {
        "content": out.content,
        "views": views,
        "view_count": len(views),
        "has_conflict_preserved": len(views) >= 3,
    }
