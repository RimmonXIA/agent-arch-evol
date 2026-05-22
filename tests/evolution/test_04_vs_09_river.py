import pytest

pytestmark = [pytest.mark.evolution]


def test_planning_no_search_goal():
    from agent_arch_evol.eval.harness import run_arch

    r = run_arch("04", "Solve river puzzle")
    assert r.error is None
    assert not (isinstance(r.output, dict) and r.output.get("goal_reached"))


def test_tot_finds_goal():
    from agent_arch_evol.eval.harness import run_arch

    r = run_arch("09", "river")
    assert r.output.get("goal_reached") is True
