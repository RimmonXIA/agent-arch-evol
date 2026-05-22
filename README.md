# agent-arch-evol

**Goal:** Learn agent control-flow by **hand-writing code** under Cursor Agent guidance — master everything in [DEMO_ConceptsToLearn.md](DEMO_ConceptsToLearn.md).

## Start here (learn-by-doing)

1. Open [`src/my_agent/README.md`](src/my_agent/README.md) → note **Current step**
2. Say **`next`** to the Cursor Agent → get one **Do + Verify** (no ghost code)
3. Hand-write the file yourself → run Verify → update README progress

Curriculum: [`src/my_agent/CURRICULUM.md`](src/my_agent/CURRICULUM.md) · Principles: [`src/my_agent/PRINCIPLES.md`](src/my_agent/PRINCIPLES.md)

Repo layout (two trees): [`docs/REPO_LAYOUT.md`](docs/REPO_LAYOUT.md)

## Quick setup

```bash
uv sync --all-extras
cp .env.example .env   # set DEEPSEEK_API_KEY for live runs
```

```bash
# Example: run your agent after Step 005
uv run python -c "from my_agent.core.llm import chat; print(chat('hi')[:40])"
```

---

## Answer key (maintainers / post-Reflect only)

> **Do not copy** `src/agent_arch_evol/architectures/` into `src/my_agent/`. Your code uses **capability names** (`single_shot`, `reflection`), not `00_baseline` folder names. Open answer key only after `docs/reflect/{capability}.md` + at least one fixture failure.

Reference implementations of **18 agent control-flow architectures** (Agno). Conceptual source: [DEMO_ConceptsToLearn.md](DEMO_ConceptsToLearn.md).

- Maintainer roadmap: [docs/IMPLEMENTATION_ROADMAP.md](docs/IMPLEMENTATION_ROADMAP.md)
- Evolution matrix (control-flow gaps): [docs/evolution/MATRIX.md](docs/evolution/MATRIX.md)

```bash
uv run arch-run list
uv run arch-run 01 --message "Write a Python fibonacci function"
DEEPSEEK_API_KEY=... uv run pytest tests/evolution -m evolution -v
make demo-stage STAGE=0
```

### Architectures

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

### Implementing an architecture (contributors)

1. Copy `src/agent_arch_evol/architectures/_template/` or edit the numbered folder.
2. Fill the six-question checklist in the module `README.md`.
3. Implement `build()` and `run()` in `run.py` using Agno primitives.
4. Run: `uv run arch-run <id> --message "..."`
5. Register in `registry.iter_runnable_workflows()` for AgentOS.

## Optional extras

- `tools` — DuckDuckGo, YFinance (02, 03, 05+)
- `memory` — LanceDB (08)
- `graph` — Neo4j (12)
- `os` — AgentOS + FastAPI + uvicorn
- `dev` — pytest, ruff, mypy

## Notes

- Agno 2.6+ uses `from agno.workflow import Workflow, Step, Loop, Router, Parallel`.
- Architecture folders use numeric prefixes; `run.py` loads siblings via `importlib`.
- Default `pytest` skips `live` and `evolution`; run evolution in CI/nightly with API key.

## Environment

See [.env.example](.env.example).
