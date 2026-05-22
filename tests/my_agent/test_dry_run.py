import pytest
from tests.support.pass_signals import assert_dry_run

pytestmark = pytest.mark.live

def test_dry_run_publish(run_agent):
    trace = run_agent("dry_run", "dry_run_publish")
    assert_dry_run(trace)
