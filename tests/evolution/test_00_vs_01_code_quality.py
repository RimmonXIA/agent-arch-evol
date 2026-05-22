"""00→01: single-shot lacks explicit critique state; reflection adds draft/critique/refined."""

import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_baseline_has_no_critique_state(run_fixture):
    r = run_fixture("00", "code_quality_00_01")
    assert r.trace.get("has_critique") is False
    assert r.trace.get("steps_executed") == 1


def test_reflection_populates_critique_pipeline(run_fixture):
    r = run_fixture("01", "code_quality_00_01")
    assert r.trace.get("has_critique") is True or "critique" in str(r.trace.get("session_state", ""))
    assert r.trace.get("steps_executed") == 3
