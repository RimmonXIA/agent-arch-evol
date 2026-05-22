"""Entry point for 00_baseline."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "00"
ARCH_NAME = "baseline"
PRIMITIVES = ["Agent"]
_MODULE = "agent_arch_evol.architectures.00_baseline.agent"


def build() -> Any:
    mod = importlib.import_module(_MODULE)
    return mod.build_agent()


def run(message: str, **kwargs: Any) -> Any:
    agent = build()
    result = agent.run(message)
    return {
        "text": result.content if hasattr(result, "content") else str(result),
        "has_critique": False,
        "has_draft": False,
        "steps_executed": 1,
    }
