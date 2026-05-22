# Repo layout — two trees

This repo has **one learning goal** and **one walled answer key**. Do not mix them.

| Path | Role | Who writes |
|------|------|------------|
| [`src/my_agent/`](../src/my_agent/) | **Learning workspace** — your agents grow here | **You** (hand-write) |
| [`src/my_agent/CURRICULUM.md`](../src/my_agent/CURRICULUM.md) | Executable steps (Do + Verify) | Read; you execute |
| [`DEMO_ConceptsToLearn.md`](../DEMO_ConceptsToLearn.md) | Concept course (six questions, control flow) | Read |
| [`docs/evolution/MATRIX.md`](evolution/MATRIX.md) + [`scenarios/evolution.yaml`](../scenarios/evolution.yaml) | Pass signals for pytest | Read; mirror in tests |
| [`src/agent_arch_evol/architectures/`](../src/agent_arch_evol/architectures/) | **Answer key** — Agno reference implementations | Maintainers; **you** only after Reflect |
| [`tests/evolution/`](../tests/evolution/) | Answer-key evolution tests | Reference after your tests fail |
| [`.cursor/`](../.cursor/) | Tutor rules, hooks, skill | Cursor Agent reads |

## Naming (MECE)

| Vocabulary | Used in | Example |
|------------|---------|---------|
| **Capability** | `src/my_agent/agents/` | `single_shot`, `reflection`, `react` |
| **arch-run ID** | Answer key + post-Reflect compare | `00`, `01`, … `17` |

Capability names go in **your** tree. Numeric arch IDs stay in the answer key — never as `stages/s00_*` folders under `my_agent/`.

## Typical flow

1. `next` → one CURRICULUM step
2. Hand-write the file(s) for that step
3. Run Verify command yourself
4. Update `src/my_agent/README.md` **Current step** (Agent must not do this for you)
5. After Reflect + fixture failure → optional `arch-run` / `architectures/` compare

See [`src/my_agent/PRINCIPLES.md`](../src/my_agent/PRINCIPLES.md) and appendix in [`CURRICULUM.md`](../src/my_agent/CURRICULUM.md) for capability ↔ arch-run mapping.
