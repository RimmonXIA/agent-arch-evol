import pytest
from tests.support.pass_signals import assert_reflection

pytestmark = pytest.mark.live

def test_reflection_gap(run_agent):
    trace = run_agent("reflection", "reflection_quality")
    assert_reflection(trace)
