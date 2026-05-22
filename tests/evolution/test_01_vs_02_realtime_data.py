import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_reflection_no_stock_tool(run_fixture):
    r = run_fixture("01", "realtime_price_01_02")
    text = str(r.trace.get("content", r.output))
    assert "172.35" not in text


def test_tool_use_calls_price_tool(run_fixture):
    r = run_fixture("02", "realtime_price_01_02")
    assert r.output.get("used_stock_tool") is True
