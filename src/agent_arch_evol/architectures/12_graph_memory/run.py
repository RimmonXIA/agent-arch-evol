"""Entry point for 12_graph_memory."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "12"
ARCH_NAME = "graph_memory"
PRIMITIVES = ["Agent", "graph"]
_MODULE = "agent_arch_evol.architectures.12_graph_memory.agent"


def build() -> Any:
    return importlib.import_module(_MODULE).build_agent()


def run(message: str, **kwargs: Any) -> Any:
    agent = build()
    result = agent.run(message)
    text = str(result.content)
    return {
        "content": text,
        "found_path": "2 hops" in text,
        "used_graph_tool": "PATH:" in text,
    }
