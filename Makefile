.PHONY: run format lint test

run:
	.venv/bin/uvicorn src.backend.main:app --reload --port 8000

format:
	.venv/bin/ruff format src tests
	.venv/bin/ruff check --fix src tests

lint:
	.venv/bin/ruff check src tests

test:
	.venv/bin/pytest tests
