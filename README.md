# my-agent-learn

**Goal:** Learn agent control-flow by **hand-writing code** under Cursor Agent guidance — master [DEMO_ConceptsToLearn.md](DEMO_ConceptsToLearn.md).

## Start here

1. Open [`src/my_agent/README.md`](src/my_agent/README.md) → **Current step**
2. Say **`next`** to Cursor Agent → one **Do + Verify** (no ghost code)
3. Hand-write the file → run Verify → update README progress yourself

| Doc | Purpose |
|-----|---------|
| [CURRICULUM](src/my_agent/CURRICULUM.md) | Executable steps |
| [PRINCIPLES](src/my_agent/PRINCIPLES.md) | Why + code growth |
| [GRADUATION](docs/GRADUATION.md) | How you prove mastery |
| [MATRIX](docs/evolution/MATRIX.md) | Capability gaps + pass signals |

Layout: [docs/REPO_LAYOUT.md](docs/REPO_LAYOUT.md)

## Setup

```bash
uv sync --extra dev
cp .env.example .env   # DEEPSEEK_API_KEY for live tests
```

```bash
uv run python -c "from my_agent.core.llm import chat; print(chat('hi')[:40])"
```

## Tests

```bash
uv run pytest -q                                    # default: skips live
DEEPSEEK_API_KEY=... uv run pytest -m live -q       # your agent tests
```

Optional Agno (CURRICULUM M5+): `uv sync --extra agno`

## Environment

See [.env.example](.env.example).
