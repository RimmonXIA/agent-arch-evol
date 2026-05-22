import pytest

from agent_arch_evol.architectures.registry import ARCH_REGISTRY


@pytest.mark.parametrize("entry", ARCH_REGISTRY, ids=lambda e: e.folder)
def test_build_does_not_raise(entry):
    module = entry.load_module()
    built = module.build()
    assert built is not None


@pytest.mark.parametrize("entry", ARCH_REGISTRY, ids=lambda e: e.folder)
def test_complete_arch_run_returns_result(entry):
    if entry.status != "complete":
        pytest.skip("scaffold only")
    module = entry.load_module()
    if entry.id in ("09", "16"):
        result = module.run("smoke")
    else:
        pytest.importorskip("os").environ.get("DEEPSEEK_API_KEY") or pytest.skip("no API key")
        result = module.run("Reply with one word: ok.")
    assert result is not None


def test_iter_runnable_workflows_nonempty():
    from agent_arch_evol.architectures.registry import iter_runnable_workflows

    assert len(iter_runnable_workflows()) >= 1
