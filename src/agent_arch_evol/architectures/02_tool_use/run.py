"""Entry point for 02_tool_use."""

from __future__ import annotations

import importlib
from typing import Any

from agent_arch_evol.eval.trace import count_tool_calls

ARCH_ID = "02"
ARCH_NAME = "tool_use"
PRIMITIVES = ["Agent", "tools"]
_MODULE = "agent_arch_evol.architectures.02_tool_use.agent"


def build() -> Any:
    return importlib.import_module(_MODULE).build_agent()


def run(message: str, **kwargs: Any) -> Any:
    agent = build()
    result = agent.run(message)
    return {
        "content": result.content,
        "tool_call_count": count_tool_calls(result),
        "used_stock_tool": "172.35" in str(result.content),
    }
