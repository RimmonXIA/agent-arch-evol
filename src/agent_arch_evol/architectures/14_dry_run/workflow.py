import hashlib
from datetime import datetime
from typing import List

from agno.agent import Agent
from agno.workflow import Step, Workflow
from agno.workflow.types import StepInput, StepOutput

from agent_arch_evol.models import get_default_model
from agent_arch_evol.workflow_helpers import get_session_state, step_message

_AUTO_APPROVE = False

_proposer = Agent(
    name="proposer",
    model=get_default_model(),
    instructions="Draft a social post with 2-3 hashtags.",
)


def publish_post(content: str, hashtags: List[str], dry_run: bool = True) -> str:
    full = f"{content}\n" + " ".join(f"#{h}" for h in hashtags)
    ts = datetime.now().isoformat()
    if dry_run:
        return f"[DRY RUN @ {ts}] Would publish:\n---\n{full}\n---"
    post_id = hashlib.md5(full.encode()).hexdigest()[:8]
    return f"[LIVE @ {ts}] Published id={post_id}"


def set_auto_approve(value: bool) -> None:
    global _AUTO_APPROVE
    _AUTO_APPROVE = value


def propose_step(step_input: StepInput) -> StepOutput:
    draft = _proposer.run(step_message(step_input)).content
    state = get_session_state(step_input)
    state["draft"] = str(draft)
    state["approved"] = False
    preview = publish_post(state["draft"], ["launch", "ai"], dry_run=True)
    state["preview"] = preview
    return StepOutput(content=preview)


def approve_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    state["approved"] = _AUTO_APPROVE
    return StepOutput(content=state["approved"])


def commit_step(step_input: StepInput) -> StepOutput:
    state = get_session_state(step_input)
    if not state.get("approved"):
        return StepOutput(content="blocked: not approved")
    live = publish_post(state["draft"], ["launch", "ai"], dry_run=False)
    state["live"] = live
    return StepOutput(content=live)


def build_workflow() -> Workflow:
    return Workflow(
        name="14_dry_run",
        session_state={"approved": False, "draft": "", "preview": ""},
        steps=[
            Step(name="propose", executor=propose_step),
            Step(name="approve", executor=approve_step),
            Step(name="commit", executor=commit_step),
        ],
    )
