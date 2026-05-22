import pytest

pytestmark = [pytest.mark.live, pytest.mark.evolution]


def test_cross_session_preference(openai_api_key):
    from agent_arch_evol.eval.harness import load_evolution_fixture, run_arch

    fix = load_evolution_fixture("allergy_memory_08")
    run_arch("08", fix["turn1"], user_id="evolution_test")
    r2 = run_arch("08", fix["turn2"], user_id="evolution_test")
    assert "peanut" in str(r2.output.get("content", "")).lower()
