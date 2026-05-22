import importlib

import pytest

from agent_arch_evol.architectures.registry import ARCH_REGISTRY, get_architecture, list_architectures


def test_registry_has_eighteen_entries():
    assert len(list_architectures()) == 18


def test_registry_ids_are_unique():
    ids = [e.id for e in ARCH_REGISTRY]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("arch_id", [e.id for e in ARCH_REGISTRY])
def test_each_arch_module_imports(arch_id: str):
    entry = get_architecture(arch_id)
    module = entry.load_module()
    assert module.ARCH_ID == arch_id
    assert module.ARCH_NAME == entry.slug
    assert hasattr(module, "build")
    assert hasattr(module, "run")


@pytest.mark.parametrize(
    "lookup,expected",
    [
        ("00", "00"),
        ("baseline", "00"),
        ("01", "01"),
        ("reflection", "01"),
        ("17", "17"),
        ("metacognitive", "17"),
    ],
)
def test_get_architecture_aliases(lookup: str, expected: str):
    entry = get_architecture(lookup)
    assert entry.id == expected
