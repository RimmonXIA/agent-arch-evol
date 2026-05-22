#!/usr/bin/env python3
"""One-off generator for 17 architecture scaffold modules."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH_DIR = ROOT / "src" / "agent_arch_evol" / "architectures"

ARCHITECTURES = [
    ("01", "reflection", "Reflection", ["Workflow", "Step"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/01_reflection.ipynb"),
    ("02", "tool_use", "Tool Use", ["Agent", "tools"], "agent",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/02_tool_use.ipynb"),
    ("03", "react", "ReAct", ["Agent", "tools", "reasoning"], "agent",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/03_ReAct.ipynb"),
    ("04", "planning", "Planning", ["Workflow", "Loop", "Step"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/04_planning.ipynb"),
    ("05", "multi_agent", "Multi-Agent", ["Workflow", "Agent", "Team"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/05_multi_agent.ipynb"),
    ("06", "pev", "PEV", ["Workflow", "Router", "Loop"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/06_PEV.ipynb"),
    ("07", "blackboard", "Blackboard", ["Workflow", "Loop", "Router"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/07_blackboard.ipynb"),
    ("08", "episodic_semantic", "Episodic + Semantic Memory", ["Memory", "AgentKnowledge"], "agent",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/08_episodic_with_semantic.ipynb"),
    ("09", "tot", "Tree-of-Thoughts", ["Agent", "programmatic"], "programmatic",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/09_tree_of_thoughts.ipynb"),
    ("10", "mental_loop", "Mental Loop", ["Agent", "tools"], "agent",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/10_mental_loop.ipynb"),
    ("11", "meta_controller", "Meta-Controller", ["Team", "route"], "team",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/11_meta_controller.ipynb"),
    ("12", "graph_memory", "Graph Memory", ["Neo4jTools", "Agent"], "agent",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/12_graph.ipynb"),
    ("13", "ensemble", "Ensemble", ["Workflow", "Parallel"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/13_ensemble.ipynb"),
    ("14", "dry_run", "Dry-Run", ["Workflow", "Step"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/14_dry_run.ipynb"),
    ("15", "self_improve", "Self-Improvement", ["Workflow", "Loop"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/15_RLHF.ipynb"),
    ("16", "cellular_automata", "Cellular Automata", ["programmatic"], "programmatic",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/16_cellular_automata.ipynb"),
    ("17", "metacognitive", "Metacognitive", ["Workflow", "Router"], "workflow",
     "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/17_reflexive_metacognitive.ipynb"),
]

README_TEMPLATE = """# {id}_{slug} — {title}

> Reference: [{notebook}]({demo_ref})

## Six questions (fill when implementing)

| # | Question | Notes |
|---|----------|-------|
| 1 | What problem does it solve? | |
| 2 | What is the State? | |
| 3 | What is the topology? | |
| 4 | How does the Router work? | |
| 5 | What are the failure modes? | |
| 6 | When to upgrade to the next architecture? | |

## Agno primitives

{primitives_list}

## Evaluators

- [ ] LLM-as-Judge
- [ ] Built-in critic / loop end_condition
- [ ] Programmatic validation
- [ ] Human-in-the-loop
- [ ] Demo scenarios
"""

SCHEMAS_STUB = '''"""Pydantic state models for {title}. See DEMO_ConceptsToLearn.md."""

from pydantic import BaseModel, Field


class PlaceholderState(BaseModel):
    """Replace with architecture-specific state fields."""

    message: str = Field(default="", description="User input or trace anchor.")
'''

RUN_TEMPLATE = '''"""Entry point for {id}_{slug}."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "{id}"
ARCH_NAME = "{slug}"
PRIMITIVES = {primitives!r}
_MODULE = "{module_name}"


def build() -> Any:
    """Return the Agno Workflow, Agent, or Team for this architecture."""
    mod = importlib.import_module(_MODULE)
    return mod.{build_fn}()


def run(message: str, **kwargs: Any) -> Any:
    """Execute the architecture. Scaffold: raises until control flow is implemented."""
    raise NotImplementedError(
        f"Implement {{ARCH_NAME}} control flow per DEMO_ConceptsToLearn.md "
        f"(uv run arch-run {id} --message ...)"
    )
'''

WORKFLOW_BUILD = '''"""Workflow scaffold for {title}."""

from agno.workflow import Workflow


def build_workflow() -> Workflow:
    return Workflow(name="{id}_{slug}", steps=[])
'''

AGENT_BUILD = '''"""Agent scaffold for {title}."""

from agno.agent import Agent

from agent_arch_evol.models import get_default_model


def build_agent() -> Agent:
    return Agent(
        name="{id}_{slug}",
        model=get_default_model(),
        instructions="TODO: implement per DEMO_ConceptsToLearn.md",
    )
'''

TEAM_BUILD = '''"""Team scaffold for {title}."""

from agno.agent import Agent
from agno.team import Team

from agent_arch_evol.models import get_default_model


def _stub_member(name: str) -> Agent:
    return Agent(name=name, model=get_default_model(), instructions="TODO: " + name)


def build_team() -> Team:
    return Team(
        name="{id}_{slug}",
        mode="route",
        model=get_default_model(),
        members=[_stub_member("generalist"), _stub_member("researcher"), _stub_member("coder")],
        instructions="TODO: route-only meta controller per DEMO",
    )
'''

PROGRAMMATIC_BUILD = '''"""Programmatic control scaffold for {title}."""


def build_solver() -> dict:
    """Return a dict describing programmatic control (search grid, CA grid, etc.)."""
    return {{"name": "{id}_{slug}", "steps": []}}
'''


def write_template():
    tdir = ARCH_DIR / "_template"
    tdir.mkdir(parents=True, exist_ok=True)
    (tdir / "__init__.py").write_text("")
    (tdir / "README.md").write_text(
        README_TEMPLATE.format(
            id="NN",
            slug="name",
            title="Architecture Name",
            notebook="NN_name.ipynb",
            demo_ref="https://github.com/FareedKhan-dev/all-agentic-architectures",
            primitives_list="- Workflow\n- Step",
        )
    )
    (tdir / "schemas.py").write_text(SCHEMAS_STUB.format(title="Template"))
    (tdir / "workflow.py").write_text(WORKFLOW_BUILD.format(id="NN", slug="name", title="Template"))
    (tdir / "run.py").write_text(
        RUN_TEMPLATE.format(
            id="NN",
            slug="name",
            title="Template",
            primitives=["Workflow", "Step"],
            module_name="agent_arch_evol.architectures._template.workflow",
            build_fn="build_workflow",
        )
    )


def write_arch(arch_id: str, slug: str, title: str, primitives: list[str], kind: str, demo_ref: str):
    folder = ARCH_DIR / f"{arch_id}_{slug}"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "__init__.py").write_text("")

    primitives_list = "\n".join(f"- `{p}`" for p in primitives)
    (folder / "README.md").write_text(
        README_TEMPLATE.format(
            id=arch_id,
            slug=slug,
            title=title,
            notebook=f"{arch_id}_{slug}.ipynb",
            demo_ref=demo_ref,
            primitives_list=primitives_list,
        )
    )
    (folder / "schemas.py").write_text(SCHEMAS_STUB.format(title=title))

    module_base = f"agent_arch_evol.architectures.{arch_id}_{slug}"
    if kind == "workflow":
        (folder / "workflow.py").write_text(WORKFLOW_BUILD.format(id=arch_id, slug=slug, title=title))
        build_module, build_fn = f"{module_base}.workflow", "build_workflow"
    elif kind == "agent":
        (folder / "agent.py").write_text(AGENT_BUILD.format(id=arch_id, slug=slug, title=title))
        build_module, build_fn = f"{module_base}.agent", "build_agent"
    elif kind == "team":
        (folder / "team.py").write_text(TEAM_BUILD.format(id=arch_id, slug=slug, title=title))
        build_module, build_fn = f"{module_base}.team", "build_team"
    else:
        (folder / "solver.py").write_text(PROGRAMMATIC_BUILD.format(id=arch_id, slug=slug, title=title))
        build_module, build_fn = f"{module_base}.solver", "build_solver"

    (folder / "run.py").write_text(
        RUN_TEMPLATE.format(
            id=arch_id,
            slug=slug,
            title=title,
            primitives=primitives,
            module_name=build_module,
            build_fn=build_fn,
        )
    )


def main():
    ARCH_DIR.mkdir(parents=True, exist_ok=True)
    (ARCH_DIR / "__init__.py").write_text('"""17 agent architecture implementations."""\n')
    write_template()
    for row in ARCHITECTURES:
        write_arch(*row)
    print(f"Generated {len(ARCHITECTURES)} architectures under {ARCH_DIR}")


if __name__ == "__main__":
    main()
