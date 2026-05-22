import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_react_no_explicit_plan(run_fixture):
    r = run_fixture("03", "ordered_revenue_03_04")
    assert "plan_existed" not in (r.output or {})


def test_planning_executes_ordered_steps(run_fixture):
    r = run_fixture("04", "ordered_revenue_03_04")
    assert r.output.get("had_plan_steps") is True
