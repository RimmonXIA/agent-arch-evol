"""Helpers for Agno Workflow session state (2.6+ API)."""

from __future__ import annotations

from typing import Any, TypeVar

T = TypeVar("T")

from agno.workflow.types import StepInput, StepOutput


def get_session_state(step_input: StepInput) -> dict[str, Any]:
    """Read/write shared state across workflow steps."""
    if step_input.workflow_session is None:
        return {}
    if step_input.workflow_session.session_data is None:
        step_input.workflow_session.session_data = {}
    return step_input.workflow_session.session_data.setdefault("session_state", {})


def step_message(step_input: StepInput) -> str:
    return step_input.get_input_as_string() or ""


def ensure_model(content: Any, model_cls: type) -> Any:
    """Coerce Agno step content into a Pydantic model when needed."""
    if content is None:
        return None
    if isinstance(content, model_cls):
        return content
    if hasattr(content, "model_dump") and type(content).__name__ == model_cls.__name__:
        return content
    if isinstance(content, str):
        try:
            return model_cls.model_validate_json(content)
        except Exception:
            pass
    if isinstance(content, dict):
        try:
            return model_cls.model_validate(content)
        except Exception:
            pass
    return content
