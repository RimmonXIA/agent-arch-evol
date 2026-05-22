"""Minimal Agno AgentOS — register runnable workflows/agents as they are implemented."""

from __future__ import annotations

from pathlib import Path

from agno.db.sqlite import SqliteDb
from agno.os import AgentOS

from agent_arch_evol.architectures.registry import (
    iter_runnable_agents,
    iter_runnable_teams,
    iter_runnable_workflows,
)
from agent_arch_evol.config import get_settings

settings = get_settings()
settings.tmp_dir.mkdir(parents=True, exist_ok=True)

agent_os = AgentOS(
    description="17 agent control-flow architectures (agent-arch-evol scaffold)",
    agents=iter_runnable_agents(),
    teams=iter_runnable_teams(),
    workflows=iter_runnable_workflows(),
    db=SqliteDb(db_file=str(settings.agno_db_path)),
    tracing=True,
)

app = agent_os.get_app()


def main() -> None:
    import uvicorn

    uvicorn.run(
        "apps.agent_os:app",
        host="0.0.0.0",
        port=7777,
        reload=True,
        reload_dirs=[str(Path(__file__).resolve().parents[1] / "src")],
    )


if __name__ == "__main__":
    main()
