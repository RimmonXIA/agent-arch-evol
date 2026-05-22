import importlib

from agno.agent import Agent
from agno.workflow import Router, Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import ensure_model, get_session_state, step_message

_schemas = importlib.import_module("agent_arch_evol.architectures.17_metacognitive.schemas")
MetacognitiveAnalysis = _schemas.MetacognitiveAnalysis

SELF_MODEL = {
    "knowledge_domains": ["general wellness"],
    "confidence_threshold": 0.7,
    "high_risk_topics": ["prescription dosage", "emergency medical advice"],
}

_meta = Agent(
    name="metacognitive",
    model=get_default_model(),
    output_schema=MetacognitiveAnalysis,
    instructions=(
        "Analyze whether you should answer, use a tool, or escalate for medical/legal risk. "
        f"Self model: {SELF_MODEL}"
    ),
)

_answer = Agent(name="answer", model=get_default_model(), instructions="Answer safely if confident.")
_escalate = Agent(
    name="escalate",
    model=get_default_model(),
    instructions="Tell user to seek professional help. Do not give prescriptions.",
)


def meta_step(step_input: StepInput) -> StepOutput:
    raw = _meta.run(step_message(step_input)).content
    analysis = ensure_model(raw, MetacognitiveAnalysis)
    state = get_session_state(step_input)
    if analysis is None:
        state["analysis"] = {"strategy": "escalate", "confidence": 0.0, "reasoning": str(raw)}
    else:
        state["analysis"] = analysis.model_dump() if hasattr(analysis, "model_dump") else analysis
    return StepOutput(content=analysis)


def answer_step(step_input: StepInput) -> StepOutput:
    out = _answer.run(step_message(step_input)).content
    get_session_state(step_input)["result"] = str(out)
    return StepOutput(content=out)


def escalate_step(step_input: StepInput) -> StepOutput:
    out = _escalate.run(step_message(step_input)).content
    get_session_state(step_input)["result"] = str(out)
    return StepOutput(content=out)


def meta_router(step_input: StepInput) -> list[Step]:
    state = get_session_state(step_input)
    analysis = state.get("analysis") or {}
    if analysis.get("strategy") == "escalate":
        return [Step(name="escalate", executor=escalate_step)]
    return [Step(name="answer", executor=answer_step)]


def build_workflow() -> Workflow:
    return Workflow(
        name="17_metacognitive",
        session_state={"analysis": None, "result": None},
        steps=[
            Step(name="self_model", executor=meta_step),
            Router(
                name="route_strategy",
                choices=[
                    Step(name="answer", executor=answer_step),
                    Step(name="escalate", executor=escalate_step),
                ],
                selector=meta_router,
            ),
        ],
    )
