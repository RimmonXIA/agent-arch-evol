"""Entry point for NN_name."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "NN"
ARCH_NAME = "name"
PRIMITIVES = ['Workflow', 'Step']
_MODULE = "agent_arch_evol.architectures._template.workflow"


def build() -> Any:
    """Return the Agno Workflow, Agent, or Team for this architecture."""
    mod = importlib.import_module(_MODULE)
    return mod.build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    """Execute the architecture. Scaffold: raises until control flow is implemented."""
    raise NotImplementedError(
        f"Implement {ARCH_NAME} control flow per DEMO_ConceptsToLearn.md "
        f"(uv run arch-run NN --message ...)"
    )
