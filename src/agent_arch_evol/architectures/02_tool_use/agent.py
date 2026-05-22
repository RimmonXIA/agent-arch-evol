from agno.agent import Agent

from agent_arch_evol.models import get_default_model
from agent_arch_evol.tools.demo import get_stock_price


def build_agent() -> Agent:
    return Agent(
        name="02_tool_use",
        model=get_default_model(),
        tools=[get_stock_price],
        instructions="Use tools for real-time data. Always call get_stock_price for stock prices.",
    )
