up:
	docker compose up --build

down:
	docker compose down

logs:
	docker compose logs -f

ps:
	docker compose ps

# Run just one service: make service=extraction-service start
start:
	docker compose up --build $(service)

demo:
	@echo "🚀 Starting all services..."
	docker compose up -d --build
	@echo "⏳ Waiting for services to become healthy..."
	@sleep 10
	@echo ""
	@echo "🔍 Health check results:"
	@for port in 8001 8002 8003 8004 8005 8006; do \
		name=$$(case $$port in \
			8001) echo "configuration-service";; \
			8002) echo "extraction-service";; \
			8003) echo "transformation-service";; \
			8004) echo "storage-service";; \
			8005) echo "search-service";; \
			8006) echo "workflow-service";; \
		esac); \
		status=$$(curl -s -o /dev/null -w "%{http_code}" http://localhost:$$port/health 2>/dev/null || echo "000"); \
		if [ "$$status" = "200" ]; then \
			echo "  ✅ $$name (port $$port) — healthy"; \
		else \
			echo "  ❌ $$name (port $$port) — status $$status"; \
		fi; \
	done

.PHONY: up down logs ps start demo
