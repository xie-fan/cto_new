.PHONY: help install install-browsers run dev test clean lint format type-check

help:
	@echo "Arknights Logistics Skills API - Development Commands"
	@echo ""
	@echo "Available commands:"
	@echo "  make install              Install Python dependencies"
	@echo "  make install-browsers     Install Playwright browsers"
	@echo "  make run                  Run the API server in production mode"
	@echo "  make dev                  Run the API server in development mode with auto-reload"
	@echo "  make test                 Run unit tests"
	@echo "  make clean                Clean up generated files and cache"
	@echo "  make lint                 Run linting checks"
	@echo "  make format               Format code with black"
	@echo "  make type-check           Run type checking with mypy"

install:
	pip install -r requirements.txt

install-browsers:
	playwright install

run:
	uvicorn app.main:app --host 0.0.0.0 --port 8000

dev:
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

test:
	pytest tests/ -v --cov=app

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".coverage" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name "dist" -exec rm -rf {} +
	find . -type d -name "build" -exec rm -rf {} +

lint:
	flake8 app tests

format:
	black app tests

type-check:
	mypy app
