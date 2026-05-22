.PHONY: sync sync-dev test test-live lint

sync:
	uv sync

sync-dev:
	uv sync --extra dev

test:
	uv sync --extra dev
	uv run pytest -q

test-live:
	uv run pytest -m live -q

lint:
	uv sync --extra dev
	uv run ruff check src tests
	uv run ruff format --check src tests
