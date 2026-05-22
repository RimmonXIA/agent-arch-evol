# 00_baseline — Baseline (single-shot)

> Control-flow baseline: one `Agent.run`, no critique, tools, or routers.

## Six questions

| # | Question | Notes |
|---|----------|-------|
| 1 | What problem does it solve? | Establishes the naive single-pass generation baseline. |
| 2 | What is the State? | Final text only; no intermediate fields. |
| 3 | What is the topology? | `user → agent → answer` (single node). |
| 4 | How does the Router work? | None. |
| 5 | What are the failure modes? | Quality variance; no recovery. |
| 6 | When to upgrade? | When output quality needs critique pass → Reflection (01). |

## Agno primitives

- `Agent`

## Evaluators

- [x] Demo scenarios
- [ ] LLM-as-Judge
- [ ] Built-in critic
- [ ] Programmatic validation
- [ ] Human-in-the-loop
