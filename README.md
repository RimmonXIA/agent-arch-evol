# agent-arch-evol

Manual implementations of **17 agent control-flow architectures** using [Agno](https://github.com/agno-agi/agno) and [uv](https://docs.astral.sh/uv/).

Conceptual reference: [DEMO_ConceptsToLearn.md](DEMO_ConceptsToLearn.md) (agno rewrite of [all-agentic-architectures](https://github.com/FareedKhan-dev/all-agentic-architectures)).

> `DESIGNER.md` is an unrelated draft (Cursor-Native AI-Tutor) and is not part of this repo's runtime.

## Quick start

```bash
uv sync --all-extras
cp .env.example .env   # set DEEPSEEK_API_KEY for live runs

uv run arch-run list
uv run arch-run 01 --message "Write a Python fibonacci function"
uv run pytest -q
uv run uvicorn apps.agent_os:app --reload
```

## Roadmap and evolution tests

- Implementation plan: [docs/IMPLEMENTATION_ROADMAP.md](docs/IMPLEMENTATION_ROADMAP.md)
- Evolution matrix (why arch N is not enough): [docs/evolution/MATRIX.md](docs/evolution/MATRIX.md)

```bash
# Live evolution tests (require DEEPSEEK_API_KEY)
make evolution
# or: DEEPSEEK_API_KEY=... uv run pytest tests/evolution -m evolution -v

# Demo commands per stage
make demo-stage STAGE=0
make demo-all
```

CI: default `pytest` skips `live` and `evolution`. Run evolution in nightly job with API key.

## Architectures

| ID | Name | Module |
|----|------|--------|
| 00 | Baseline (single-shot) | `architectures/00_baseline` |
| 01 | Reflection | `architectures/01_reflection` |
| 02 | Tool Use | `architectures/02_tool_use` |
| 03 | ReAct | `architectures/03_react` |
| 04 | Planning | `architectures/04_planning` |
| 05 | Multi-Agent | `architectures/05_multi_agent` |
| 06 | PEV | `architectures/06_pev` |
| 07 | Blackboard | `architectures/07_blackboard` |
| 08 | Episodic + Semantic Memory | `architectures/08_episodic_semantic` |
| 09 | Tree-of-Thoughts | `architectures/09_tot` |
| 10 | Mental Loop | `architectures/10_mental_loop` |
| 11 | Meta-Controller | `architectures/11_meta_controller` |
| 12 | Graph Memory | `architectures/12_graph_memory` |
| 13 | Ensemble | `architectures/13_ensemble` |
| 14 | Dry-Run | `architectures/14_dry_run` |
| 15 | Self-Improvement | `architectures/15_self_improve` |
| 16 | Cellular Automata | `architectures/16_cellular_automata` |
| 17 | Metacognitive | `architectures/17_metacognitive` |

## Implementing an architecture

1. Copy `src/agent_arch_evol/architectures/_template/` or edit the numbered folder.
2. Fill the six-question checklist in `README.md` (problem, state, topology, router, failure modes, when to upgrade).
3. Implement `build()` and `run()` in `run.py` using Agno primitives directly.
4. Run: `uv run arch-run <id> --message "..."`
5. Register runnable workflows in `registry.iter_runnable_workflows()` for AgentOS.

## Optional extras

- `tools` — DuckDuckGo, YFinance (02, 03, 05+)
- `memory` — LanceDB (08)
- `graph` — Neo4j (12)
- `os` — AgentOS + FastAPI + uvicorn
- `dev` — pytest, ruff, mypy

## Notes

- Agno 2.6+ uses `from agno.workflow import Workflow, Step, Loop, Router, Parallel` (not `workflow.v2`).
- Architecture folders use numeric prefixes (`01_reflection`); `run.py` loads sibling modules via `importlib` because Python cannot parse `from .01_reflection import ...`.
- Stub `run()` raises `NotImplementedError` with a clear message until you implement control flow.

## Environment

See [.env.example](.env.example).
