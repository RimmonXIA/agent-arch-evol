import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


def pytest_configure(config):
    config.addinivalue_line("markers", "live: calls a real LLM (requires DEEPSEEK_API_KEY)")


def pytest_collection_modifyitems(config, items):
    if config.getoption("-m") and "live" in config.getoption("-m"):
        return
    skip_live = pytest.mark.skip(reason="need -m live to run LLM integration tests")
    for item in items:
        if "live" in item.keywords:
            item.add_marker(skip_live)


@pytest.fixture
def has_llm_api_key() -> bool:
    return bool(os.getenv("DEEPSEEK_API_KEY"))
