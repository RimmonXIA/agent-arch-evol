import pytest
from tests.support.pass_signals import assert_tool_use

pytestmark = pytest.mark.live

def test_tool_use_live_price(run_agent):
    trace = run_agent("tool_use", "tool_use_live_price")
    assert_tool_use(trace)
