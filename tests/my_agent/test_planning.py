import pytest
from tests.support.pass_signals import assert_planning

pytestmark = pytest.mark.live

def test_planning_ordered_steps(run_agent):
    trace = run_agent("planning", "planning_ordered_steps")
    assert_planning(trace)
