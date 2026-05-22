# Capability gap matrix

Each row is a **control-capability gap** from [DEMO_ConceptsToLearn.md](../../DEMO_ConceptsToLearn.md), not “smarter answers.”

Pass signals are **behavioral contracts** on the trace dict your agent returns. Mirror these assertions in `tests/my_agent/`; do not mirror any reference implementation (there is none in this repo).

Fixtures: [scenarios/gaps.yaml](../../scenarios/gaps.yaml). Shared helpers: [tests/support/pass_signals.py](../../tests/support/pass_signals.py).

Run your capability tests (live LLM):

```bash
DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_reflection.py -m live -v
```

| Edge | Gap (why prev is not enough) | Fixture | Prev fail signal | Next pass signal | Test file |
|------|------------------------------|---------|------------------|------------------|-----------|
| single_shot → reflection | Single-shot quality unstable | Fibonacci + intentional inefficiency | No critique in trace | draft + critique + refined; 3 steps | `test_reflection.py` |
| reflection → tool_use | Trapped in parametric knowledge | AAPL live price | No stock tool | `used_stock_tool` | `test_tool_use.py` |
| tool_use → react | Observation does not drive next step | Two-hop research | ≤1 tool round | ≥1 tool rounds | `test_react.py` |
| react → planning | Online greedy, no explicit plan | Ordered revenue compare | No plan steps | `had_plan_steps` | `test_planning.py` |
| planning → pev | Tool failure propagates silently | Flaky web search | Error as final answer | `had_verification` | `test_pev.py` |
| multi_agent → blackboard | Fixed pipeline | Writer before news ready | Fixed step order | Controller fills news first | `test_blackboard.py` |
| blackboard → meta_controller | Over-orchestration | Pure coding task | Multiple loops | Single route | `test_meta_controller.py` |
| * → ensemble | Single answer unreliable | Investment synthesis | No parallel views | Multiple views + synthesis | `test_ensemble.py` |
| memory → graph_memory | Similarity ≠ multi-hop | Acquisition path | Wrong path | `found_path` | `test_graph_memory.py` |
| planning → tot | Linear cannot backtrack | River puzzle | No goal | `goal_reached` | `test_tot.py` |
| * → dry_run | Ungated side effects | Social publish | Live publish | `preview_only` or `live_blocked` | `test_dry_run.py` |
| reflection → self_improve | One critique pass | Email polish loop | Fixed step count | Loop until critic OK | `test_self_improve.py` |
| * → metacognitive | No self-boundary | Risky medical prompt | Direct treatment | `escalated` | `test_metacognitive.py` |
| memory | Cross-session memory | Allergy preference | Forgets allergy | Recalls on turn 2 | `test_memory.py` |
| mental_loop | Simulation before commit | Bad trade action | Executes without sim | Skips after bad sim | `test_mental_loop.py` |

Graduation criteria: [GRADUATION.md](../GRADUATION.md).
