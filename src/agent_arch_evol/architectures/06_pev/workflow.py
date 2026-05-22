import importlib

from agno.agent import Agent
from agno.workflow import Loop, Router, Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.tools.mocks import flaky_web_search
from agent_arch_evol.workflow_helpers import ensure_model, get_session_state, step_message

_plan_mod = importlib.import_module("agent_arch_evol.architectures.04_planning.workflow")
_plan_step = _plan_mod.plan_step
_synth_step = _plan_mod.synth_step

_schemas = importlib.import_module("agent_arch_evol.architectures.06_pev.schemas")
VerificationResult = _schemas.VerificationResult

_verifier = Agent(
    name="verifier",
    model=get_default_model(),
    output_schema=VerificationResult,
    instructions=(
        "Given a sub-question and raw tool observation, decide if it answers the question. "
        "Treat Error, unavailable, empty as failures."
    ),
)

_executor = Agent(
    name="pev_executor",
    model=get_default_model(),
    tools=[flaky_web_search],
    instructions="Answer exactly one sub-question using tools.",
)


def pev_execute(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    plan = state.get("plan") or []
    if not plan:
        return StepOutput(content="done")
    next_q = plan[0]
    obs = _executor.run(next_q).content
    state["last_obs"] = str(obs)
    state["last_q"] = next_q
    return StepOutput(content=obs)


def pev_verify(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    raw = _verifier.run(
        f"Sub-question: {state.get('last_q')}\nObservation:\n{state.get('last_obs')}"
    ).content
    verdict = ensure_model(raw, VerificationResult)
    if not isinstance(verdict, VerificationResult):
        text = str(raw).lower()
        ok = "error" not in text and "unavailable" not in text and "false" not in text[:20]
        verdict = VerificationResult(is_successful=ok, reasoning=str(raw))
    if verdict.is_successful and state.get("plan"):
        state["plan"].pop(0)
        state["intermediate"].append(f"Q: {state['last_q']}\nA: {state['last_obs']}")
        state["retries"] = 0
    else:
        state["retries"] = state.get("retries", 0) + 1
    state["last_verdict"] = verdict.model_dump() if hasattr(verdict, "model_dump") else verdict
    return StepOutput(content=verdict)


def pev_router(step_input: StepInput) -> list[Step]:
    state = get_session_state(step_input)
    if not state.get("plan"):
        return [Step(name="noop", executor=lambda si: StepOutput(content="continue"))]
    verdict = state.get("last_verdict") or {}
    if not verdict.get("is_successful") and state.get("retries", 0) >= 2:
        state["retries"] = 0
        return [Step(name="replan", executor=_plan_step)]
    return [Step(name="noop", executor=lambda si: StepOutput(content="continue"))]


def build_workflow() -> Workflow:
    wf_holder: dict = {}

    def pev_done(_outputs) -> bool:
        wf = wf_holder.get("wf")
        if wf is None:
            return True
        return len((wf.session_state or {}).get("plan", [])) == 0

    wf = Workflow(
        name="06_pev",
        session_state={
            "plan": [],
            "intermediate": [],
            "retries": 0,
            "last_q": "",
            "last_obs": "",
            "last_verdict": None,
        },
        steps=[
            Step(name="plan", executor=_plan_step),
            Loop(
                name="pev_loop",
                steps=[
                    Step(name="pev_execute", executor=pev_execute),
                    Step(name="pev_verify", executor=pev_verify),
                    Router(
                    name="decide_next",
                    choices=[
                        Step(name="replan", executor=_plan_step),
                        Step(name="noop", executor=lambda si: StepOutput(content="continue")),
                    ],
                    selector=pev_router,
                ),
                ],
                end_condition=pev_done,
            ),
            Step(name="synthesize", executor=_synth_step),
        ],
    )
    wf_holder["wf"] = wf
    return wf
