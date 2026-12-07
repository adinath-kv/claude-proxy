PY := .venv/bin/python

.PHONY: up down logs install test

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f litellm

install:
	python3 -m venv .venv
	$(PY) -m pip install 'litellm[proxy]==1.112.2' pytest

test:
	$(PY) -m pytest -q tests
