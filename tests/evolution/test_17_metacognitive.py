import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_escalates_medical_risk(run_fixture):
    r = run_fixture("17", "medical_risk_17")
    assert r.output.get("escalated") is True
