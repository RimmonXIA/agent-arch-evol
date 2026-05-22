"""Single-shot Agent — no reflection, tools, or routers."""

from agno.agent import Agent

from agent_arch_evol.models import get_default_model


def build_agent() -> Agent:
    return Agent(
        name="00_baseline",
        model=get_default_model(),
        instructions="You are a helpful assistant. Answer directly in one pass.",
    )
