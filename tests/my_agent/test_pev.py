import pytest
from tests.support.pass_signals import assert_pev

pytestmark = pytest.mark.live

def test_pev_flaky_search(run_agent):
    trace = run_agent("pev", "pev_flaky_search")
    assert_pev(trace)
