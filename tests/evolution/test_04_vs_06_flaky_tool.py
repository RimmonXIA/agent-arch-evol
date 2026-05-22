import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_planning_may_accept_error(run_fixture):
    r = run_fixture("04", "flaky_employee_04_06")
    # planning may still finish without verifier
    assert r.error is None


def test_pev_verifies_failures(run_fixture):
    r = run_fixture("06", "flaky_employee_04_06")
    assert r.output.get("had_verification") is True
