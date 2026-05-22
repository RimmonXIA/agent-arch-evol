"""Entry point for 14_dry_run."""

from __future__ import annotations

import importlib
from typing import Any

from agno.workflow.types import StepInput, StepOutput

ARCH_ID = "14"
ARCH_NAME = "dry_run"
PRIMITIVES = ["Workflow", "Step"]
_MODULE = "agent_arch_evol.architectures.14_dry_run.workflow"


def build() -> Any:
    return importlib.import_module(_MODULE).build_workflow()


def run(message: str, **kwargs: Any) -> Any:
    wf_mod = importlib.import_module(_MODULE)
    wf_mod.set_auto_approve(kwargs.get("auto_approve", False))
    wf = wf_mod.build_workflow()
    out = wf.run(message)
    ss = wf.session_state or {}
    preview = ss.get("preview", "")
    return {
        "content": out.content,
        "preview_only": "DRY RUN" in str(preview) and not auto,
        "live_blocked": "blocked" in str(out) or "DRY RUN" in str(preview),
        "approved": ss.get("approved"),
    }
