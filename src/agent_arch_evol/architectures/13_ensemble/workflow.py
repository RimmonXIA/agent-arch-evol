from agno.agent import Agent
from agno.workflow import Parallel, Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import get_session_state, step_message

_model = get_default_model()


def _view_agent(name: str, stance: str) -> Agent:
    return Agent(
        name=name,
        model=_model,
        instructions=f"Answer the investment question from a {stance} perspective. Be concise.",
    )


def run_view(key: str, stance: str):
    agent = _view_agent(key, stance)

    def step(step_input: StepInput) -> StepOutput:
        out = agent.run(step_message(step_input)).content
        views = get_session_state(step_input).setdefault("views", {})
        views[key] = str(out)
        return StepOutput(content=out)

    return step


_aggregator = Agent(
    name="cio",
    model=_model,
    instructions="Synthesize parallel analyst views. Preserve disagreements and risks.",
)


def aggregate_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    views = state.get("views", {})
    import json

    out = _aggregator.run(f"Views:\n{json.dumps(views, indent=2)}").content
    state["final"] = str(out)
    return StepOutput(content=out)


def build_workflow() -> Workflow:
    return Workflow(
        name="13_ensemble",
        session_state={"views": {}},
        steps=[
            Parallel(
                "analysts",
                Step(name="bullish", executor=run_view("bullish", "bullish growth")),
                Step(name="value", executor=run_view("value", "value")),
                Step(name="quant", executor=run_view("quant", "quantitative")),
            ),
            Step(name="cio_synth", executor=aggregate_step),
        ],
    )
