.PHONY: help sync lint lint-fix format typecheck test integration-test security ci clean

# Default target
help:
	@echo "Available commands:"
	@echo "  make sync            - Update and sync dependencies"
	@echo "  make lint            - Run Ruff linting"
	@echo "  make lint-fix        - Run Ruff linting with auto-fix"
	@echo "  make format          - Apply Ruff formatting"
	@echo "  make typecheck       - Run mypy type checking"
	@echo "  make test            - Run unit tests with coverage"
	@echo "  make integration-test - Run integration tests (requires external services)"
	@echo "  make security        - Run Bandit security scan"
	@echo "  make ci              - Run full CI/CD pipeline"
	@echo "  make clean           - Clean cache directories"

# Sync dependencies
sync:
	@echo "🔄 Syncing dependencies..."
	@uv sync --all-extras
	@echo "✅ Dependencies synced"

# Linting
lint:
	@uv run ruff check src/ tests/

# Linting with auto-fix
lint-fix:
	@uv run ruff check --fix src/ tests/

# Formatting
format:
	@uv run ruff format src/ tests/

# Type checking
typecheck:
	@uv run mypy src/ tests/

# Testing
test:
	@uv run pytest tests/unit_tests --cov=python_template_repo --cov-report=term-missing --cov-fail-under=80 -v

# Integration testing
integration-test:
	@uv run pytest tests/integration_tests/ -m integration -v

# Security scanning
security:
	@uv run bandit -c pyproject.toml -r src/ -f screen

# Full CI/CD pipeline
ci:
	@echo "🔍 Running Full CI/CD Pipeline..."
	@echo "================================="
	@echo "1️⃣  Ruff Linting..."
	@$(MAKE) lint || (echo "❌ Linting failed" && exit 1)
	@echo "✅ Linting passed"
	@echo ""
	@echo "2️⃣  Ruff Formatting (Check)..."
	@uv run ruff format --check src/ tests/ || (echo "❌ Formatting check failed" && exit 1)
	@echo "✅ Formatting passed"
	@echo ""
	@echo "3️⃣  MyPy Type Checking..."
	@$(MAKE) typecheck || (echo "❌ Type checking failed" && exit 1)
	@echo "✅ Type checking passed"
	@echo ""
	@echo "4️⃣  Bandit Security Scan..."
	@$(MAKE) security || (echo "❌ Security scan failed" && exit 1)
	@echo "✅ Security scan passed"
	@echo ""
	@echo "5️⃣  Running Tests..."
	@$(MAKE) test || (echo "❌ Tests failed" && exit 1)
	@echo ""
	@echo "================================="
	@echo "🎉 All CI/CD checks passed!"

# Clean cache directories and artifacts
clean:
	@echo "🧹 Cleaning artifacts..."
	@rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov/
	@rm -rf __pycache__ build/ dist/ *.egg-info .eggs/
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@echo "✅ Clean complete"

