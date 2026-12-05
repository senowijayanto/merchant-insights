.PHONY: up down infra run-api run-ai test test-go test-py lint fmt

COMPOSE = docker compose -f deploy/docker-compose.yml --env-file .env

up:
	$(COMPOSE) up -d --build

down:
	$(COMPOSE) down

infra:
	$(COMPOSE) up -d postgres redis

run-api:
	cd services/merchant-api && set -a && . ../../.env && set +a && go run ./cmd/server

run-ai:
	cd services/ai-service && uv run --env-file ../../.env uvicorn ai_service.main:app --reload --port 8000

test: test-go test-py

test-go:
	cd services/merchant-api && go test ./...

test-py:
	cd services/ai-service && uv run pytest

lint:
	cd services/merchant-api && go vet ./...
	cd services/ai-service && uv run ruff check . && uv run ruff format --check .
	cd contracts && buf lint

fmt:
	cd services/merchant-api && gofmt -w .
	cd services/ai-service && uv run ruff format .
