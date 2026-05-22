"""Entry point for 05_multi_agent."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "05"
ARCH_NAME = "multi_agent"
PRIMITIVES = ["Workflow", "Agent"]
_MODULE = "agent_arch_evol.architectures.05_multi_agent.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    return {
        "content": out.content,
        "step_order": ["news", "tech", "fin", "write"],
        "session_state": ss,
        "fixed_pipeline": True,
    }
