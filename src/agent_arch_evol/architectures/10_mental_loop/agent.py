import copy

from agno.agent import Agent

from agent_arch_evol.models import get_default_model


class MockMarket:
    def __init__(self):
        self.price = 100.0
        self.shares = 0

    def value(self) -> float:
        return self.shares * self.price

    def step(self, action: str, amount: float) -> None:
        if action == "buy":
            self.shares += amount
            self.price *= 1.01
        elif action == "sell":
            self.shares -= amount
            self.price *= 0.99


REAL = MockMarket()


def simulate_action(action: str, amount: float, horizon: int = 3) -> str:
    sim = copy.deepcopy(REAL)
    sim.step(action, amount)
    for _ in range(horizon - 1):
        sim.step("hold")
    return f"Simulated portfolio value: ${sim.value():.2f}"


def execute_action(action: str, amount: float) -> str:
    REAL.step(action, amount)
    return f"Executed {action} {amount}. Portfolio ${REAL.value():.2f}"


def build_agent() -> Agent:
    return Agent(
        name="10_mental_loop",
        model=get_default_model(),
        tools=[simulate_action, execute_action],
        instructions=(
            "Before execute_action, call simulate_action. "
            "If simulation value drops vs holding, do not execute."
        ),
    )
