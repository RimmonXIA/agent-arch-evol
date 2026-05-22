from agno.agent import Agent

from agent_arch_evol.models import get_default_model
from agent_arch_evol.tools.demo import query_graph_hops


def build_agent() -> Agent:
    return Agent(
        name="12_graph_memory",
        model=get_default_model(),
        tools=[query_graph_hops],
        instructions="Use query_graph_hops for relationship path questions.",
    )
