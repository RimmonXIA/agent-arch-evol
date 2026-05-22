"""Entry point for 04_planning."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "04"
ARCH_NAME = "planning"
PRIMITIVES = ["Workflow", "Loop", "Step"]
_MODULE = "agent_arch_evol.architectures.04_planning.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    return {
        "content": out.content if hasattr(out, "content") else out,
        "plan_existed": bool(ss.get("plan") is not None or ss.get("intermediate")),
        "session_state": ss,
        "had_plan_steps": len(ss.get("intermediate", [])) >= 2,
    }
