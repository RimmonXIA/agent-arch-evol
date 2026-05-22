# Implementation Roadmap

> **Maintainers only** — not the learner curriculum. If you are learning, follow [`src/my_agent/CURRICULUM.md`](../src/my_agent/CURRICULUM.md).  
> **Roadmap Phase** ≠ learner `stages/sNN_*` paths (banned under `src/my_agent/`).

Hand-written implementations of 18 control-flow architectures (00–17) on Agno.  
Conceptual reference: [DEMO_ConceptsToLearn.md](../DEMO_ConceptsToLearn.md).

Evolution test matrix: [evolution/MATRIX.md](evolution/MATRIX.md).

## Definition of Done (per architecture)

- [ ] `run(message)` executes end-to-end
- [ ] Module `README.md` — all six questions filled
- [ ] Matching evolution test(s) pass with `pytest -m evolution` (live LLM)
- [ ] `scenarios/default.yaml` demo runs via `uv run arch-run <id>`
- [ ] Registered in AgentOS when `build()` produces runnable steps/agent/team

## Status legend

| Status | Meaning |
|--------|---------|
| `scaffold` | Placeholder only |
| `in_progress` | Partial implementation |
| `complete` | DoD met |

## Roadmap Phase 0 — Baseline and quality loop

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 00 | baseline | complete | — |
| 01 | reflection | complete | 00 |

**DoD:** `test_00_vs_01_code_quality` passes.

## Roadmap Phase 1 — World interaction

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 02 | tool_use | complete | 01 |
| 03 | react | complete | 02 |

**DoD:** `test_01_vs_02_realtime_data`, `test_02_vs_03_multi_hop_research`.

## Roadmap Phase 2 — Explicit control flow

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 04 | planning | complete | 03 |
| 06 | pev | complete | 04 |

**DoD:** `test_03_vs_04_ordered_steps`, `test_04_vs_06_flaky_tool_recovery`.

## Roadmap Phase 3 — Multi-agent orchestration

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 05 | multi_agent | complete | 04 |
| 07 | blackboard | complete | 05 |
| 11 | meta_controller | complete | 07 |
| 13 | ensemble | complete | 01 |

**DoD:** `test_05_vs_07_dynamic_reorder`, `test_07_vs_11_single_shot_routing`, `test_single_vs_13_conflict_preserved`.

## Roadmap Phase 4 — Long-term state

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 08 | episodic_semantic | complete | 03 |
| 12 | graph_memory | complete | 08 |

**DoD:** `test_08_cross_session_preference`, `test_08_vs_12_multi_hop_relation`.

## Roadmap Phase 5 — Search, simulation, emergence

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 09 | tot | complete | 04 |
| 10 | mental_loop | complete | 03 |
| 16 | cellular_automata | complete | — |

**DoD:** `test_04_vs_09_river_crossing`, `test_10_simulation_blocks_bad_trade`; 16 programmatic oracle.

## Roadmap Phase 6 — Trust boundaries

| ID | Arch | Status | evolution_prev |
|----|------|--------|----------------|
| 14 | dry_run | complete | 02 |
| 15 | self_improve | complete | 01 |
| 17 | metacognitive | complete | 03 |

**DoD:** `test_14_no_live_side_effect`, `test_01_vs_15_iterative_email`, `test_17_escalates_medical_risk`.

## Roadmap Phase 7 — Full exhibit

All 00–17 `status=complete`; `make demo-all`; AgentOS lists all runnable components.

## Commands

```bash
uv run arch-run list
uv run arch-run 01 --scenario default
uv run pytest -q                          # scaffold (no live)
DEEPSEEK_API_KEY=... uv run pytest tests/evolution -m evolution
make demo-stage STAGE=0
python scripts/check_roadmap.py
```
