"""Entry point for 15_self_improve."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "15"
ARCH_NAME = "self_improve"
PRIMITIVES = ["Workflow", "Loop"]
_MODULE = "agent_arch_evol.architectures.15_self_improve.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf = build()
    out = wf.run(message)
    ss = wf.session_state or {}
    return {
        "content": out.content,
        "revision": ss.get("revision", 0),
        "approved": (ss.get("last_critique") or {}).get("is_approved"),
        "iterative": ss.get("revision", 0) > 1,
    }
