"""Reflection workflow: generator → critic → refiner."""

import importlib

from agno.agent import Agent
from agno.workflow import Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import get_session_state, step_message

_schemas = importlib.import_module("agent_arch_evol.architectures.01_reflection.schemas")
DraftCode = _schemas.DraftCode
Critique = _schemas.Critique
RefinedCode = _schemas.RefinedCode

_model = get_default_model()

_generator = Agent(
    name="generator",
    model=_model,
    output_schema=DraftCode,
    instructions="You are an expert Python programmer. Write code and a brief explanation.",
)

_critic = Agent(
    name="critic",
    model=_model,
    output_schema=Critique,
    instructions=(
        "You are a senior code reviewer. Analyze for bugs, inefficiencies and PEP8 issues."
    ),
)

_refiner = Agent(
    name="refiner",
    model=_model,
    output_schema=RefinedCode,
    instructions="Rewrite the code, incorporating every suggestion from the critique.",
)


def generator_step(step_input: StepInput) -> StepOutput:
    msg = step_message(step_input)
    draft = _generator.run(msg).content
    state = get_session_state(step_input)
    state["draft"] = draft.model_dump() if hasattr(draft, "model_dump") else draft
    return StepOutput(content=draft)


def critic_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    draft_data = state.get("draft", {})
    code = draft_data.get("code", "") if isinstance(draft_data, dict) else getattr(draft_data, "code", "")
    critique = _critic.run(f"Review this code:\n```python\n{code}\n```").content
    state["critique"] = critique.model_dump() if hasattr(critique, "model_dump") else critique
    return StepOutput(content=critique)


def refiner_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    draft_data = state.get("draft", {})
    critique_data = state.get("critique", {})
    if step_input.previous_step_output and step_input.previous_step_output.content:
        c = step_input.previous_step_output.content
        critique_data = c.model_dump() if hasattr(c, "model_dump") else c
    code = draft_data.get("code", "") if isinstance(draft_data, dict) else ""
    import json

    prompt = (
        f"Original code:\n```python\n{code}\n```\n"
        f"Critique: {json.dumps(critique_data, indent=2)}\nProduce the refined code."
    )
    refined = _refiner.run(prompt).content
    state["refined"] = refined.model_dump() if hasattr(refined, "model_dump") else refined
    return StepOutput(content=refined)


def build_workflow() -> Workflow:
    return Workflow(
        name="01_reflection",
        session_state={"draft": None, "critique": None, "refined": None},
        steps=[
            Step(name="generator_step", executor=generator_step),
            Step(name="critic_step", executor=critic_step),
            Step(name="refiner_step", executor=refiner_step),
        ],
    )
