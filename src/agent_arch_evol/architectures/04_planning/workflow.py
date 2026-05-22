import importlib

from agno.agent import Agent
from agno.workflow import Loop, Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import ensure_model, get_session_state, step_message
from agent_arch_evol.tools.demo import mock_revenue

_schemas = importlib.import_module("agent_arch_evol.architectures.04_planning.schemas")
Plan = _schemas.Plan

_planner = Agent(
    name="planner",
    model=get_default_model(),
    output_schema=Plan,
    instructions="Decompose the request into ordered atomic steps.",
)

_executor = Agent(
    name="executor",
    model=get_default_model(),
    tools=[mock_revenue],
    instructions="Execute exactly one sub-step using tools.",
)


def plan_step(step_input: StepInput) -> StepOutput:
    raw = _planner.run(step_message(step_input)).content
    plan = ensure_model(raw, Plan)
    if plan is None:
        plan = Plan(steps=[step_message(step_input)])
    state = get_session_state(step_input)
    state["plan"] = list(plan.steps)
    state["intermediate"] = []
    return StepOutput(content=plan)


def execute_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    if not state.get("plan"):
        return StepOutput(content="done")
    next_q = state["plan"].pop(0)
    obs = _executor.run(next_q).content
    state["intermediate"].append(f"Q: {next_q}\nA: {obs}")
    return StepOutput(content=obs)


def synth_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    notes = "\n\n".join(state.get("intermediate", []))
    synth = Agent(
        name="synthesizer",
        model=get_default_model(),
        instructions="Combine intermediate notes into a final answer.",
    )
    out = synth.run(f"Notes:\n{notes}\nFinal answer:").content
    state["final"] = str(out)
    return StepOutput(content=out)


def plan_is_empty(outputs) -> bool:
    return True  # replaced below


def _plan_done(_outputs) -> bool:
    return False


def build_workflow() -> Workflow:
    wf_holder: dict = {}

    def plan_done(_outputs) -> bool:
        wf = wf_holder.get("wf")
        if wf is None:
            return True
        ss = wf.session_state or {}
        return len(ss.get("plan", [])) == 0

    wf = Workflow(
        name="04_planning",
        session_state={"plan": [], "intermediate": []},
        steps=[
            Step(name="plan", executor=plan_step),
            Loop(
                name="execute_all",
                steps=[Step(name="execute_one", executor=execute_step)],
                end_condition=plan_done,
            ),
            Step(name="synthesize", executor=synth_step),
        ],
    )
    wf_holder["wf"] = wf
    return wf
