"""Entry point for 08_episodic_semantic."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "08"
ARCH_NAME = "episodic_semantic"
PRIMITIVES = ["Memory", "AgentKnowledge"]
_MODULE = "agent_arch_evol.architectures.08_episodic_semantic.agent"


def build() -> Any:
    return importlib.import_module(_MODULE).build_agent()


def run(message: str, **kwargs: Any) -> Any:
    agent = build()
    user_id = kwargs.get("user_id", "default")
    result = agent.run(message, user_id=user_id)
    return {
        "content": result.content,
        "user_id": user_id,
        "remembered": "remember_user_fact" in str(result),
    }
