import json
from pathlib import Path

from agno.agent import Agent

from agent_arch_evol.config import get_settings
from agent_arch_evol.models import get_default_model

MEMORY_FILE = get_settings().tmp_dir / "episodic_memory.json"


def _load_memory() -> dict:
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    return {}


def _save_memory(data: dict) -> None:
    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    MEMORY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def remember_user_fact(user_id: str, fact: str) -> str:
    data = _load_memory()
    data.setdefault(user_id, []).append(fact)
    _save_memory(data)
    return f"Stored memory for {user_id}"


def recall_user_facts(user_id: str) -> str:
    facts = _load_memory().get(user_id, [])
    return "\n".join(facts) if facts else "No memories stored."


def build_agent() -> Agent:
    return Agent(
        name="08_episodic_semantic",
        model=get_default_model(),
        tools=[remember_user_fact, recall_user_facts],
        instructions=(
            "When user shares preferences, call remember_user_fact. "
            "Before recommendations, call recall_user_facts."
        ),
    )
