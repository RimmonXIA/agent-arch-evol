from agno.agent import Agent

from agent_arch_evol.models import get_default_model
from agent_arch_evol.tools.demo import get_stock_price, mock_headline_search


def build_agent() -> Agent:
    return Agent(
        name="03_react",
        model=get_default_model(),
        tools=[get_stock_price, mock_headline_search],
        instructions=[
            "You are a research assistant.",
            "Think step by step. Use tools when you need observations.",
            "After each tool result, decide what you still need before answering.",
        ],
        reasoning=True,
    )
