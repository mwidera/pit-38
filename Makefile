crypto:
	uv run python -m crypto

stock:
	uv run python -m stock

plugins:
	uv run python -m plugins

format:
	uv run ruff format .

lint:
	uv run ruff check .

test:
	uv run pytest tests/

all: format lint test