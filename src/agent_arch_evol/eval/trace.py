"""Extract observable control-flow signals from architecture runs."""

from __future__ import annotations

from typing import Any


def extract_trace(arch_id: str, output: Any, raw_run: Any = None) -> dict[str, Any]:
    """Build a normalized trace dict for evolution assertions."""
    trace: dict[str, Any] = {"arch_id": arch_id, "output_type": type(output).__name__}

    if isinstance(output, dict):
        trace.update(output)
        return trace

    if hasattr(output, "model_dump"):
        trace["content"] = output.model_dump()
    elif hasattr(output, "content"):
        c = output.content
        trace["content"] = c.model_dump() if hasattr(c, "model_dump") else c
    else:
        trace["content"] = output

    if raw_run is not None:
        if hasattr(raw_run, "to_dict"):
            trace["run"] = raw_run.to_dict()
        elif hasattr(raw_run, "model_dump"):
            trace["run"] = raw_run.model_dump()
        metrics = getattr(raw_run, "metrics", None)
        if metrics:
            trace["tool_call_count"] = getattr(metrics, "tool_calls", None)

    return trace


def count_tool_calls(run_output: Any) -> int:
    """Best-effort tool call count from Agno run output."""
    if run_output is None:
        return 0
    for attr in ("tools", "tool_calls"):
        items = getattr(run_output, attr, None)
        if items:
            return len(items)
    run_dict = run_output.to_dict() if hasattr(run_output, "to_dict") else {}
    messages = run_dict.get("messages") or []
    count = 0
    for msg in messages:
        if isinstance(msg, dict) and msg.get("tool_calls"):
            count += len(msg["tool_calls"])
    return count
