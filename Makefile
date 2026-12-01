.PHONY: install test lint run
install:
	python -m pip install -e ".[dev]"
test:
	pytest -q
lint:
	ruff check .
run:
	uvicorn atlas_api.main:app --reload
