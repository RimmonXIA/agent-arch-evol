import pytest
from tests.support.pass_signals import assert_single_shot

pytestmark = pytest.mark.live

def test_single_shot_trace(run_agent):
    trace = run_agent("single_shot", "reflection_quality")
    assert_single_shot(trace)
