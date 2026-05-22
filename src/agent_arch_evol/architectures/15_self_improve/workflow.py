import importlib

from agno.agent import Agent
from agno.workflow import Loop, Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import get_session_state, step_message

_schemas = importlib.import_module("agent_arch_evol.architectures.15_self_improve.schemas")
EmailDraft = _schemas.EmailDraft
EmailCritique = _schemas.EmailCritique

_gen = Agent(
    name="email_gen",
    model=get_default_model(),
    output_schema=EmailDraft,
    instructions="Write a concise professional follow-up email.",
)

_critic = Agent(
    name="email_critic",
    model=get_default_model(),
    output_schema=EmailCritique,
    instructions="Strictly critique tone, clarity, and professionalism.",
)


def gen_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    state["revision"] = state.get("revision", 0) + 1
    draft = _gen.run(step_message(step_input)).content
    state["last_email"] = draft.model_dump() if hasattr(draft, "model_dump") else draft
    return StepOutput(content=draft)


def critic_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    critique = _critic.run(f"Email:\n{state.get('last_email')}").content
    state["last_critique"] = critique.model_dump() if hasattr(critique, "model_dump") else critique
    return StepOutput(content=critique)


def build_workflow() -> Workflow:
    wf_holder: dict = {}

    def should_stop(outputs) -> bool:
        wf = wf_holder.get("wf")
        if wf is None:
            return True
        ss = wf.session_state or {}
        crit = ss.get("last_critique") or {}
        if crit.get("is_approved"):
            return True
        return ss.get("revision", 0) >= 3

    wf = Workflow(
        name="15_self_improve",
        session_state={"revision": 0},
        steps=[
            Loop(
                name="refine_loop",
                steps=[
                    Step(name="gen", executor=gen_step),
                    Step(name="critic", executor=critic_step),
                ],
                end_condition=should_stop,
            ),
        ],
    )
    wf_holder["wf"] = wf
    return wf
