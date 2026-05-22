"""Live tests for learner agents — templates; pass after you implement each capability."""

from __future__ import annotations

import importlib
import os
from pathlib import Path

import pytest
import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

AGENT_MODULES: dict[str, str] = {
    "single_shot": "my_agent.agents.single_shot",
    "reflection": "my_agent.agents.reflection.run",
}

@pytest.fixture(scope="session")
def llm_api_key():
    key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not key:
        pytest.skip("DEEPSEEK_API_KEY required")
    return key

@pytest.fixture(scope="session")
def gap_prompts():
    path = ROOT / "scenarios" / "gaps.yaml"
    data = yaml.safe_load(path.read_text()) or {}
    return data.get("fixtures", {})

@pytest.fixture
def run_agent(llm_api_key, gap_prompts):
    def _run(capability: str, fixture_id: str, **kwargs):
        mod_path = AGENT_MODULES.get(capability)
        if not mod_path:
            pytest.skip(f"AGENT_MODULES missing {capability!r}")
        mod = importlib.import_module(mod_path)
        raw = gap_prompts[fixture_id]
        message = raw if isinstance(raw, str) else raw.get("message", "")
        return mod.run(message, **kwargs)

    return _run
