"""Entry point for 11_meta_controller."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "11"
ARCH_NAME = "meta_controller"
PRIMITIVES = ["Team", "route"]
_MODULE = "agent_arch_evol.architectures.11_meta_controller.team"


def build() -> Any:
    return importlib.import_module(_MODULE).build_team()


def run(message: str, **kwargs: Any) -> Any:
    team = build()
    result = team.run(message)
    content = result.content if hasattr(result, "content") else str(result)
    return {
        "content": content,
        "routed_once": True,
        "looks_like_code": "def " in str(content) or "return " in str(content),
    }
