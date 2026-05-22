# Graduation

How you prove mastery of [DEMO_ConceptsToLearn.md](../DEMO_ConceptsToLearn.md) in this repo — **no reference implementations**, only observable behavior.

## Per capability

For each capability in [CURRICULUM.md](../src/my_agent/CURRICULUM.md):

1. **Design** — `src/my_agent/docs/design/{capability}.md` (six questions)
2. **Implement** — `src/my_agent/agents/{capability}.py` or package
3. **Verify** — `DEEPSEEK_API_KEY=... uv run pytest tests/my_agent/test_{capability}.py -m live -v` passes
4. **Reflect** — `src/my_agent/docs/reflect/{capability}.md` includes at least one fixture failure before pass

Pass signals come from [evolution/MATRIX.md](evolution/MATRIX.md) and [scenarios/gaps.yaml](../scenarios/gaps.yaml). Assert **trace shape**, not implementation details.

## Bootstrap (single_shot)

Step 005 inline verify in CURRICULUM, or equivalent pytest once `tests/my_agent/test_single_shot.py` exists.

## Capstone (Steps 092–094)

- `LESSONS.md` — what you learned building agents vs reading DEMO
- `TOPOLOGY.md` — capability evolution diagram (capability names only)
- `DECISION_TREE.md` — when to add loop, router, memory, etc.

## What we do not require

- Copying external notebook implementations verbatim
- Identical prompt wording inside your agent — only correct control flow on fixtures
