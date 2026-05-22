"""Entry point for 07_blackboard."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "07"
ARCH_NAME = "blackboard"
PRIMITIVES = ["Workflow", "Loop", "Router"]
_MODULE = "agent_arch_evol.architectures.07_blackboard.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    return {
        "content": out.content,
        "next_agent": ss.get("next_agent"),
        "blackboard": ss.get("blackboard", {}),
        "controller_steps": list(ss.get("blackboard", {}).keys()),
    }
