"""Shared pytest helpers for gap fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def gap_prompts() -> dict:
    path = ROOT / "scenarios" / "gaps.yaml"
    data = yaml.safe_load(path.read_text()) or {}
    return data.get("fixtures", {})
