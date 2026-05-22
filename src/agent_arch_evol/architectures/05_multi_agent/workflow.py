from agno.agent import Agent
from agno.workflow import Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import get_session_state, step_message


def _section_agent(name: str, role: str) -> Agent:
    return Agent(
        name=name,
        model=get_default_model(),
        instructions=f"You are a {role}. Produce a short markdown section only.",
    )


_news = _section_agent("news_analyst", "financial news analyst")
_tech = _section_agent("technical_analyst", "technical analyst")
_fin = _section_agent("financial_analyst", "financial analyst")
_writer = _section_agent("report_writer", "investment memo writer")


def _run_section(agent: Agent, key: str):
    def step(step_input: StepInput) -> StepOutput:
        out = agent.run(step_message(step_input)).content
        get_session_state(step_input)[key] = str(out)
        return StepOutput(content=out)

    return step


def build_workflow() -> Workflow:
    return Workflow(
        name="05_multi_agent",
        session_state={},
        steps=[
            Step(name="news", executor=_run_section(_news, "news")),
            Step(name="tech", executor=_run_section(_tech, "tech")),
            Step(name="fin", executor=_run_section(_fin, "fin")),
            Step(name="write", executor=_run_section(_writer, "final_report")),
        ],
    )
