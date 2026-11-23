# Makefile for FastAPI Observability Project
# Common commands for development and deployment

.PHONY: help up down build logs clean test

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

up: ## Start all services
	docker compose up -d

down: ## Stop all services
	docker compose down

build: ## Build FastAPI app image from source
	docker compose build

rebuild: ## Rebuild and restart all services
	docker compose up -d --build

logs: ## View logs for all services
	docker compose logs -f

logs-app: ## View logs for app-a only
	docker compose logs -f app-a

logs-grafana: ## View Grafana logs
	docker compose logs -f grafana

status: ## Show status of all services
	docker compose ps

clean: ## Stop all services and remove volumes
	docker compose down -v

restart: ## Restart all services
	docker compose restart

test-siege: ## Run siege load test
	bash request-script.sh

test-trace: ## Send a request with specific trace ID
	bash trace.sh

install-loki-driver-amd64: ## Install Loki Docker Driver (AMD64)
	docker plugin install grafana/loki-docker-driver:3.3.2-amd64 --alias loki --grant-all-permissions

install-loki-driver-arm64: ## Install Loki Docker Driver (ARM64)
	docker plugin install grafana/loki-docker-driver:3.3.2-arm64 --alias loki --grant-all-permissions
