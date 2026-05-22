# Repo layout

Single learning tree — you hand-write everything under `src/my_agent/`.

| Path | Role | Who writes |
|------|------|------------|
| [`src/my_agent/`](../src/my_agent/) | Agents + runtime + design docs | **You** |
| [`DEMO_ConceptsToLearn.md`](../DEMO_ConceptsToLearn.md) | Concept course | Read |
| [`docs/evolution/MATRIX.md`](evolution/MATRIX.md) | Capability gaps + pass signals | Read |
| [`scenarios/gaps.yaml`](../scenarios/gaps.yaml) | Fixture prompts | Read |
| [`docs/GRADUATION.md`](GRADUATION.md) | Graduation criteria | Read |
| [`tests/my_agent/`](../tests/my_agent/) | Live pytest templates | Extend as you graduate |
| [`tests/support/`](../tests/support/) | Shared pass-signal helpers | Read only |
| [`.cursor/`](../.cursor/) | Tutor rules + hooks | Cursor Agent |

## Flow

1. `next` → one CURRICULUM step  
2. Hand-write the file(s)  
3. Run Verify  
4. Update `src/my_agent/README.md` **Current step** (Agent must not do this)  
5. At Step 014+, wire your agent into `tests/my_agent/conftest.py` `AGENT_MODULES`

Capability names (`single_shot`, `reflection`, …) are the only folder/module vocabulary in `src/my_agent/`.
