import pytest
from tests.support.pass_signals import assert_react_multi_hop

pytestmark = pytest.mark.live

def test_react_multi_hop(run_agent):
    trace = run_agent("react", "react_multi_hop")
    assert_react_multi_hop(trace)
