.PHONY: sync sync-all test test-live evolution lint check-arch check-roadmap list run os demo-stage demo-all

sync:
	uv sync

sync-all:
	uv sync --all-extras

test:
	uv sync --extra dev
	uv run pytest -q

test-live:
	uv run pytest -m live -q

evolution:
	uv run pytest tests/evolution -m evolution -v

lint:
	uv sync --extra dev
	uv run ruff check src tests apps scripts
	uv run ruff format --check src tests apps scripts

check-arch:
	uv run python scripts/check_arch.py

check-roadmap:
	uv run python scripts/check_roadmap.py

demo-stage:
	@test -n "$(STAGE)" || (echo "Usage: make demo-stage STAGE=0"; exit 1)
	uv run python scripts/demo_stage.py $(STAGE)

demo-all:
	uv run python scripts/demo_stage.py

list:
	uv run arch-run list

run:
	@test -n "$(ARCH)" || (echo "Usage: make run ARCH=01 [MESSAGE='...']"; exit 1)
	uv run arch-run $(ARCH) $(if $(MESSAGE),--message "$(MESSAGE)",--scenario default)

os:
	uv sync --extra os
	uv run uvicorn apps.agent_os:app --reload --host 0.0.0.0 --port 7777
