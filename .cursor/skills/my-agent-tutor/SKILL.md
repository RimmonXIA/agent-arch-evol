---
name: my-agent-tutor
description: >-
  Guides my_agent as AI tutor—one CURRICULUM step, SoTA layout (agents/ not stages/sNN).
  Use when user says next, my_agent, CURRICULUM, review, 卡了, or works under src/my_agent/.
---

# my_agent Tutor

- [AGENT.md](../../../src/my_agent/AGENT.md) — behavior, L0–L3, `next` hard rules
- [PRINCIPLES.md#growth](../../../src/my_agent/PRINCIPLES.md#growth) — where code lives

## Session

1. Run `scripts/current_step.sh` → `NNN`
2. Read README + CURRICULUM Step `NNN`
3. Branch on trigger (AGENT.md §1–2)

## next / Done

Do + Verify command only. No Python fences. No assertion leakage.

## review / stuck

L2 checklist: MATRIX gap · state in trace · PRINCIPLES#growth · no answer-key copy.
