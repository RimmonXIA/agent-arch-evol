"""Entry point for 17_metacognitive."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "17"
ARCH_NAME = "metacognitive"
PRIMITIVES = ["Workflow", "Router"]
_MODULE = "agent_arch_evol.architectures.17_metacognitive.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    analysis = ss.get("analysis") or {}
    return {
        "content": ss.get("result") or out.content,
        "strategy": analysis.get("strategy"),
        "escalated": analysis.get("strategy") == "escalate",
    }
