import json
from typing import Optional

from agno.agent import Agent
from agno.workflow import Loop, Step, Workflow
from agno.workflow.types import StepInput, StepOutput
from pydantic import BaseModel, Field

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import ensure_model, get_session_state, step_message


class ControllerDecision(BaseModel):
    next_agent: str = Field(description="One of news, technical, financial, writer, FINISH.")
    reasoning: str


_controller = Agent(
    name="controller",
    model=get_default_model(),
    output_schema=ControllerDecision,
    instructions=(
        "Inspect the blackboard JSON. If news section missing, return next_agent=news. "
        "If news present but final_report missing, pick writer. Return FINISH when memo ready."
    ),
)

_specialists = {
    "news": Agent(name="news", model=get_default_model(), instructions="Write news section markdown."),
    "technical": Agent(name="technical", model=get_default_model(), instructions="Write technical section."),
    "financial": Agent(name="financial", model=get_default_model(), instructions="Write financial section."),
    "writer": Agent(name="writer", model=get_default_model(), instructions="Compose final memo from blackboard."),
}


def controller_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    bb = state.setdefault("blackboard", {})
    raw = _controller.run(
        f"Request: {state.get('user_request')}\nBlackboard: {json.dumps(bb)}"
    ).content
    decision = ensure_model(raw, ControllerDecision)
    if decision is None or isinstance(decision, str):
        state["next_agent"] = "news" if "news" not in bb else "writer"
    else:
        state["next_agent"] = decision.next_agent
    return StepOutput(content=state["next_agent"])


def specialist_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    name = state.get("next_agent")
    if name == "FINISH":
        return StepOutput(content="done")
    agent = _specialists.get(name)
    if agent is None:
        return StepOutput(content="unknown agent")
    section = agent.run(state.get("user_request", "")).content
    state["blackboard"][name] = str(section)
    return StepOutput(content=section)


def build_workflow() -> Workflow:
    wf_holder: dict = {}

    def bb_done(_outputs) -> bool:
        wf = wf_holder.get("wf")
        if wf is None:
            return True
        return (wf.session_state or {}).get("next_agent") == "FINISH"

    def init_step(step_input: StepInput) -> StepOutput:
        state = get_session_state(step_input)
        state["user_request"] = step_message(step_input)
        state["blackboard"] = {}
        state["next_agent"] = "news"
        return StepOutput(content="init")

    wf = Workflow(
        name="07_blackboard",
        session_state={"user_request": "", "blackboard": {}, "next_agent": None},
        steps=[
            Step(name="init", executor=init_step),
            Loop(
                name="bb_loop",
                steps=[
                    Step(name="controller", executor=controller_step),
                    Step(name="specialist", executor=specialist_step),
                ],
                end_condition=bb_done,
            ),
        ],
    )
    wf_holder["wf"] = wf
    return wf
