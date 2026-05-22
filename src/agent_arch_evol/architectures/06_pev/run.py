"""Entry point for 06_pev."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "06"
ARCH_NAME = "pev"
PRIMITIVES = ["Workflow", "Router", "Loop"]
_MODULE = "agent_arch_evol.architectures.06_pev.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    return {
        "content": out.content if hasattr(out, "content") else out,
        "retries": ss.get("retries", 0),
        "verdict": ss.get("last_verdict"),
        "accepted_error_as_final": "Error" in str(out) and not ss.get("intermediate"),
        "had_verification": ss.get("last_verdict") is not None,
    }
