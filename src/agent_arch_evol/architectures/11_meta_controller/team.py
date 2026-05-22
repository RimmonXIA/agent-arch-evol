from agno.agent import Agent
from agno.team import Team

from agent_arch_evol.models import get_default_model


def build_team() -> Team:
    model = get_default_model()
    return Team(
        name="11_meta_controller",
        mode="route",
        model=model,
        members=[
            Agent(name="generalist", model=model, instructions="General Q&A."),
            Agent(name="researcher", model=model, instructions="Research tasks."),
            Agent(
                name="coder",
                model=model,
                instructions="Python coding tasks only. Return code.",
            ),
        ],
        instructions=(
            "Route exactly one member: coder for Python coding, researcher for research, "
            "generalist otherwise. Do not execute the task yourself."
        ),
    )
