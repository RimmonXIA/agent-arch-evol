"""Registry of all agent architectures (00 baseline + 01–17)."""

from __future__ import annotations

import importlib
from dataclasses import dataclass
from typing import Any, Literal

ArchStatus = Literal["scaffold", "in_progress", "complete"]


@dataclass(frozen=True)
class ArchEntry:
    id: str
    slug: str
    title: str
    primitives: tuple[str, ...]
    module_path: str
    demo_ref: str
    build_kind: str  # workflow | agent | team | programmatic
    status: ArchStatus = "scaffold"
    stage: int = 7
    evolution_prev: str | None = None

    @property
    def folder(self) -> str:
        return f"{self.id}_{self.slug}"

    def load_module(self) -> Any:
        return importlib.import_module(f"agent_arch_evol.architectures.{self.folder}.run")


ARCH_REGISTRY: tuple[ArchEntry, ...] = (
    ArchEntry(
        "00", "baseline", "Baseline (single-shot)", ("Agent",),
        "agent_arch_evol.architectures.00_baseline.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures",
        "agent", status="complete", stage=0, evolution_prev=None,
    ),
    ArchEntry(
        "01", "reflection", "Reflection", ("Workflow", "Step"),
        "agent_arch_evol.architectures.01_reflection.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/01_reflection.ipynb",
        "workflow", status="complete", stage=0, evolution_prev="00",
    ),
    ArchEntry(
        "02", "tool_use", "Tool Use", ("Agent", "tools"),
        "agent_arch_evol.architectures.02_tool_use.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/02_tool_use.ipynb",
        "agent", status="complete", stage=1, evolution_prev="01",
    ),
    ArchEntry(
        "03", "react", "ReAct", ("Agent", "tools", "reasoning"),
        "agent_arch_evol.architectures.03_react.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/03_ReAct.ipynb",
        "agent", status="complete", stage=1, evolution_prev="02",
    ),
    ArchEntry(
        "04", "planning", "Planning", ("Workflow", "Loop", "Step"),
        "agent_arch_evol.architectures.04_planning.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/04_planning.ipynb",
        "workflow", status="complete", stage=2, evolution_prev="03",
    ),
    ArchEntry(
        "05", "multi_agent", "Multi-Agent", ("Workflow", "Agent", "Team"),
        "agent_arch_evol.architectures.05_multi_agent.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/05_multi_agent.ipynb",
        "workflow", status="complete", stage=3, evolution_prev="04",
    ),
    ArchEntry(
        "06", "pev", "PEV", ("Workflow", "Router", "Loop"),
        "agent_arch_evol.architectures.06_pev.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/06_PEV.ipynb",
        "workflow", status="complete", stage=2, evolution_prev="04",
    ),
    ArchEntry(
        "07", "blackboard", "Blackboard", ("Workflow", "Loop", "Router"),
        "agent_arch_evol.architectures.07_blackboard.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/07_blackboard.ipynb",
        "workflow", status="complete", stage=3, evolution_prev="05",
    ),
    ArchEntry(
        "08", "episodic_semantic", "Episodic + Semantic Memory", ("Memory", "AgentKnowledge"),
        "agent_arch_evol.architectures.08_episodic_semantic.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/08_episodic_with_semantic.ipynb",
        "agent", status="complete", stage=4, evolution_prev="03",
    ),
    ArchEntry(
        "09", "tot", "Tree-of-Thoughts", ("Agent", "programmatic"),
        "agent_arch_evol.architectures.09_tot.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/09_tree_of_thoughts.ipynb",
        "programmatic", status="complete", stage=5, evolution_prev="04",
    ),
    ArchEntry(
        "10", "mental_loop", "Mental Loop", ("Agent", "tools"),
        "agent_arch_evol.architectures.10_mental_loop.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/10_mental_loop.ipynb",
        "agent", status="complete", stage=5, evolution_prev="03",
    ),
    ArchEntry(
        "11", "meta_controller", "Meta-Controller", ("Team", "route"),
        "agent_arch_evol.architectures.11_meta_controller.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/11_meta_controller.ipynb",
        "team", status="complete", stage=3, evolution_prev="07",
    ),
    ArchEntry(
        "12", "graph_memory", "Graph Memory", ("Neo4jTools", "Agent"),
        "agent_arch_evol.architectures.12_graph_memory.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/12_graph.ipynb",
        "agent", status="complete", stage=4, evolution_prev="08",
    ),
    ArchEntry(
        "13", "ensemble", "Ensemble", ("Workflow", "Parallel"),
        "agent_arch_evol.architectures.13_ensemble.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/13_ensemble.ipynb",
        "workflow", status="complete", stage=3, evolution_prev="01",
    ),
    ArchEntry(
        "14", "dry_run", "Dry-Run", ("Workflow", "Step"),
        "agent_arch_evol.architectures.14_dry_run.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/14_dry_run.ipynb",
        "workflow", status="complete", stage=6, evolution_prev="02",
    ),
    ArchEntry(
        "15", "self_improve", "Self-Improvement", ("Workflow", "Loop"),
        "agent_arch_evol.architectures.15_self_improve.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/15_RLHF.ipynb",
        "workflow", status="complete", stage=6, evolution_prev="01",
    ),
    ArchEntry(
        "16", "cellular_automata", "Cellular Automata", ("programmatic",),
        "agent_arch_evol.architectures.16_cellular_automata.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/16_cellular_automata.ipynb",
        "programmatic", status="complete", stage=5, evolution_prev=None,
    ),
    ArchEntry(
        "17", "metacognitive", "Metacognitive", ("Workflow", "Router"),
        "agent_arch_evol.architectures.17_metacognitive.run",
        "https://github.com/FareedKhan-dev/all-agentic-architectures/blob/main/17_reflexive_metacognitive.ipynb",
        "workflow", status="complete", stage=6, evolution_prev="03",
    ),
)


def _normalize_id(arch_id: str) -> str:
    key = arch_id.strip().lower().replace("-", "_")
    if key.isdigit():
        return key.zfill(2)
    for entry in ARCH_REGISTRY:
        if key in (entry.slug, entry.folder, f"arch_{entry.id}", entry.id.lstrip("0")):
            return entry.id
        if key == entry.id:
            return entry.id
        if key.endswith(entry.slug) or key.endswith(entry.id):
            return entry.id
    raise KeyError(f"Unknown architecture: {arch_id}")


def list_architectures() -> list[ArchEntry]:
    return list(ARCH_REGISTRY)


def get_architecture(arch_id: str) -> ArchEntry:
    nid = _normalize_id(arch_id)
    for entry in ARCH_REGISTRY:
        if entry.id == nid:
            return entry
    raise KeyError(f"Unknown architecture: {arch_id}")


def iter_complete() -> list[ArchEntry]:
    return [e for e in ARCH_REGISTRY if e.status == "complete"]


def iter_runnable_workflows() -> list[Any]:
    workflows = []
    for entry in ARCH_REGISTRY:
        if entry.build_kind != "workflow" or entry.status != "complete":
            continue
        module = entry.load_module()
        try:
            wf = module.build()
            steps = getattr(wf, "steps", None) or []
            if steps:
                workflows.append(wf)
        except Exception:
            continue
    return workflows


def iter_runnable_agents() -> list[Any]:
    agents = []
    for entry in ARCH_REGISTRY:
        if entry.build_kind != "agent" or entry.status != "complete":
            continue
        module = entry.load_module()
        try:
            agent = module.build()
            if agent is not None:
                agents.append(agent)
        except Exception:
            continue
    return agents


def iter_runnable_teams() -> list[Any]:
    teams = []
    for entry in ARCH_REGISTRY:
        if entry.build_kind != "team" or entry.status != "complete":
            continue
        module = entry.load_module()
        try:
            team = module.build()
            if team is not None:
                teams.append(team)
        except Exception:
            continue
    return teams
