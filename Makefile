# Development server
dev:
	uv run uvicorn app.main:app --reload

# Celery worker
celery:
	DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/local/lib uv run celery -A app.celery_app worker --loglevel=info

# Start Redis service
redis-start:
	brew services start redis

# Stop Redis service
redis-stop:
	brew services stop redis

# Check Redis status
redis-status:
	@brew services list | grep redis || true
	@redis-cli ping 2>/dev/null && echo "✓ Redis is responding" || echo "✗ Redis is not responding"

# Start all services (Redis + dev server)
start-all: redis-start dev

# Setup: ensure Redis is running before starting Celery
setup:
	@echo "Checking Redis..."
	@brew services list | grep -q "redis.*started" || brew services start redis
	@sleep 1
	@redis-cli ping > /dev/null 2>&1 && echo "✓ Redis ready" || (echo "✗ Redis failed to start" && exit 1)
