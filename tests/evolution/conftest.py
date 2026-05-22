"""Evolution test fixtures — live LLM required."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
import yaml
from dotenv import load_dotenv

from agent_arch_evol.eval.harness import run_arch, run_evolution_fixture

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")
TRACES_DIR = ROOT / "tmp" / "traces"


def pytest_configure(config):
    config.addinivalue_line("markers", "evolution: architecture gap demonstration (live LLM)")


@pytest.fixture(scope="session")
def openai_api_key() -> str:
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        pytest.skip("OPENAI_API_KEY required for evolution tests")
    return key


@pytest.fixture
def evolution_prompts() -> dict:
    path = ROOT / "scenarios" / "evolution.yaml"
    data = yaml.safe_load(path.read_text()) or {}
    return data.get("fixtures", {})


@pytest.fixture
def run_live(openai_api_key):
    def _run(arch_id: str, message: str, **kwargs):
        result = run_arch(arch_id, message, **kwargs)
        if result.error:
            TRACES_DIR.mkdir(parents=True, exist_ok=True)
            trace_path = TRACES_DIR / f"{arch_id}_error.txt"
            trace_path.write_text(result.error, encoding="utf-8")
            pytest.fail(f"arch {arch_id} failed: {result.error}")
        return result

    return _run


@pytest.fixture
def run_fixture(openai_api_key):
    def _run(arch_id: str, fixture_id: str, **kwargs):
        result = run_evolution_fixture(arch_id, fixture_id, **kwargs)
        if result.error:
            pytest.fail(f"arch {arch_id} fixture {fixture_id}: {result.error}")
        return result

    return _run
