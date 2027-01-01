.PHONY: check fix run
.RECIPEPREFIX = >

check:
> uv run ruff format --check .
> uv run ruff check .
> uv run mypy
> uv run lint-imports
> uv run pytest

fix:
> uv run ruff format .
> uv run ruff check --fix .

run:
> uv run python -X dev -m contaeficaz.bootstrap
