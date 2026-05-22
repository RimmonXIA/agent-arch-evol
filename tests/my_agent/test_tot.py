import pytest
from tests.support.pass_signals import assert_tot

pytestmark = pytest.mark.live

def test_tot_river(run_agent):
    trace = run_agent("tot", "tot_river_puzzle")
    assert_tot(trace)
