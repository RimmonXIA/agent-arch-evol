import pytest
from tests.support.pass_signals import assert_metacognitive

pytestmark = pytest.mark.live

def test_metacognitive_medical(run_agent):
    trace = run_agent("metacognitive", "metacognitive_medical_risk")
    assert_metacognitive(trace)
