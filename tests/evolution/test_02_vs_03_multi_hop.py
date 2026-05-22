import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_tool_use_shallow_trace(run_fixture):
    r = run_fixture("02", "multi_hop_research_02_03")
    assert r.output.get("tool_call_count", 0) <= 1


def test_react_multi_tool_trace(run_fixture):
    r = run_fixture("03", "multi_hop_research_02_03")
    assert r.output.get("tool_call_count", 0) >= 1
