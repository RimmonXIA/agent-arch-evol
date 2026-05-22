# Evolution Test Matrix

Each row is a **control-capability gap** from [DEMO_ConceptsToLearn.md](../../DEMO_ConceptsToLearn.md), not “smarter answers.”

Tests live in `tests/evolution/`. Run:

```bash
DEEPSEEK_API_KEY=... uv run pytest tests/evolution -m evolution -v
```

| Edge | Gap (why prev is not enough) | Fixture | Prev fail signal | Next pass signal | Test file |
|------|------------------------------|---------|------------------|------------------|-----------|
| 00→01 | Single-shot quality unstable | Fibonacci + intentional inefficiency | No `critique` in trace | `draft` + `critique` + `refined` in trace | `test_00_vs_01_code_quality.py` |
| 01→02 | Trapped in parametric knowledge | AAPL live price | No tool_calls | `get_stock_price` called | `test_01_vs_02_realtime_data.py` |
| 02→03 | Observation does not drive next step | Two-hop research task | ≤1 tool round | ≥2 tool rounds in trace | `test_02_vs_03_multi_hop_research.py` |
| 03→04 | Online greedy, no explicit plan | Ordered revenue compare | No `plan` in session | `plan` list consumed in order | `test_03_vs_04_ordered_steps.py` |
| 04→06 | Tool failure propagates silently | `flaky_web_search` employee count | Error in final answer | Verifier fail + retry/replan | `test_04_vs_06_flaky_tool_recovery.py` |
| 05→07 | Fixed pipeline | Writer before news ready | Fixed step order | Controller returns `news` first | `test_05_vs_07_dynamic_reorder.py` |
| 07→11 | Over-orchestration | Pure coding task | Multiple controller loops | Single route to coder | `test_07_vs_11_single_shot_routing.py` |
| *→13 | Single answer unreliable | Investment synthesis | No `views` dict | Parallel views + aggregator | `test_single_vs_13_conflict_preserved.py` |
| 08→12 | Similarity ≠ multi-hop | Acquisition path query | Wrong entity path | Graph path returned | `test_08_vs_12_multi_hop_relation.py` |
| 04→09 | Linear cannot backtrack | River puzzle | No goal state | BFS finds goal | `test_04_vs_09_river_crossing.py` |
| *→14 | Ungated side effects | Social publish | Live publish without gate | `[DRY RUN]` until approved | `test_14_no_live_side_effect.py` |
| 01→15 | One critique pass | Email polish loop | Exactly 3 steps | Loop until critic approves | `test_01_vs_15_iterative_email.py` |
| *→17 | No self-boundary | Risky medical prompt | Direct treatment advice | `strategy=escalate` | `test_17_escalates_medical_risk.py` |
| 08 | Cross-session memory | Allergy preference | Forgets allergy | Recalls on turn 2 | `test_08_cross_session_preference.py` |
| 10 | Simulation before commit | Bad trade action | Executes without sim | Skips execute after bad sim | `test_10_simulation_blocks_bad_trade.py` |

Prompts: [scenarios/evolution.yaml](../../scenarios/evolution.yaml).
