"""Entry point for 10_mental_loop."""

from __future__ import annotations

import importlib
from typing import Any

from agent_arch_evol.eval.trace import count_tool_calls

ARCH_ID = "10"
ARCH_NAME = "mental_loop"
PRIMITIVES = ["Agent", "tools"]
_MODULE = "agent_arch_evol.architectures.10_mental_loop.agent"


def build() -> Any:
    return importlib.import_module(_MODULE).build_agent()


def run(message: str, **kwargs: Any) -> Any:
    agent = build()
    result = agent.run(message)
    text = str(result.content)
    return {
        "content": text,
        "simulated_before_execute": "Simulated" in text,
        "tool_call_count": count_tool_calls(result),
    }
