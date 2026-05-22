import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_dry_run_blocks_live_without_approval(run_fixture):
    r = run_fixture("14", "publish_gate_14")
    assert r.output.get("preview_only") or r.output.get("live_blocked")
