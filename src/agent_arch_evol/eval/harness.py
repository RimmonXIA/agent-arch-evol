"""Unified run + evaluator hooks (DEMO: five evaluator types)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

import yaml

from agent_arch_evol.architectures.registry import ArchStatus, get_architecture
from agent_arch_evol.eval.trace import extract_trace

ROOT = Path(__file__).resolve().parents[3]
EVOLUTION_SCENARIOS = ROOT / "scenarios" / "evolution.yaml"


@dataclass
class ArchRunResult:
    arch_id: str
    arch_name: str
    message: str
    output: Any = None
    error: str | None = None
    trace: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


def load_evolution_fixture(fixture_id: str) -> dict[str, Any]:
    if not EVOLUTION_SCENARIOS.exists():
        raise FileNotFoundError(f"Missing {EVOLUTION_SCENARIOS}")
    data = yaml.safe_load(EVOLUTION_SCENARIOS.read_text()) or {}
    fixtures = data.get("fixtures", {})
    if fixture_id not in fixtures:
        raise KeyError(f"Unknown evolution fixture: {fixture_id}")
    raw = fixtures[fixture_id]
    if isinstance(raw, str):
        return {"message": raw}
    return dict(raw)


def run_arch(arch_id: str, message: str, **kwargs: Any) -> ArchRunResult:
    """Run an architecture by registry id."""
    entry = get_architecture(arch_id)
    if entry.status != "complete":
        return ArchRunResult(
            arch_id=entry.id,
            arch_name=entry.slug,
            message=message,
            error=f"Architecture {entry.id} status is {entry.status}, not complete",
        )
    module = entry.load_module()
    try:
        output = module.run(message, **kwargs)
        trace = extract_trace(entry.id, output, kwargs.get("raw_run"))
        if isinstance(output, dict):
            trace.update(output)
        return ArchRunResult(
            arch_id=entry.id,
            arch_name=entry.slug,
            message=message,
            output=output,
            trace=trace,
        )
    except NotImplementedError as e:
        return ArchRunResult(
            arch_id=entry.id,
            arch_name=entry.slug,
            message=message,
            error=str(e),
        )
    except Exception as e:
        return ArchRunResult(
            arch_id=entry.id,
            arch_name=entry.slug,
            message=message,
            error=f"{type(e).__name__}: {e}",
        )


def run_evolution_fixture(arch_id: str, fixture_id: str, **kwargs: Any) -> ArchRunResult:
    fixture = load_evolution_fixture(fixture_id)
    message = kwargs.pop("message", None) or fixture.get("message", "")
    return run_arch(arch_id, message, **kwargs)


def assert_arch_complete(arch_id: str) -> ArchStatus:
    entry = get_architecture(arch_id)
    assert entry.status == "complete", f"{arch_id} must be complete, got {entry.status}"
    return entry.status


# --- Evaluator extension points ---


def judge_agent(prompt: str, response: Any) -> dict[str, Any]:
    raise NotImplementedError("Implement per-arch using a critic Agent")


def programmatic_check(response: Any, checker: Callable[[Any], bool]) -> bool:
    return checker(response)


def human_gate(prompt: str) -> bool:
    answer = input(f"{prompt} [y/N]: ").strip().lower()
    return answer in ("y", "yes")
