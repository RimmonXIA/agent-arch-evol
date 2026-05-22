"""Workflow scaffold for Template."""

from agno.workflow import Workflow


def build_workflow() -> Workflow:
    return Workflow(name="NN_name", steps=[])
