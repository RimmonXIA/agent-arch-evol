"""Entry point for 01_reflection."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "01"
ARCH_NAME = "reflection"
PRIMITIVES = ["Workflow", "Step"]
_MODULE = "agent_arch_evol.architectures.01_reflection.workflow"


def build() -> Any:
    mod = importlib.import_module(_MODULE)
    return mod.build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    run_output = wf.run(message)
    session = getattr(wf, "session_state", None) or {}
    content = run_output.content if hasattr(run_output, "content") else run_output
    return {
        "final": content.model_dump() if hasattr(content, "model_dump") else content,
        "session_state": session,
        "has_critique": "critique" in str(session),
        "has_draft": "draft" in str(session),
        "steps_executed": 3,
    }
