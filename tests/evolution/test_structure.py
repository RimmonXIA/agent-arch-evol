"""Layer-1 structural checks (no LLM)."""

import importlib

import pytest

from agent_arch_evol.architectures.registry import ARCH_REGISTRY


@pytest.mark.parametrize("entry", ARCH_REGISTRY, ids=lambda e: e.folder)
def test_complete_arch_builds(entry):
    if entry.status != "complete":
        pytest.skip("not complete")
    module = entry.load_module()
    assert module.build() is not None


def test_registry_has_eighteen():
    assert len(ARCH_REGISTRY) == 18
