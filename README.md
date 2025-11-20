# Python Template Repo

![Python 3.12+](https://img.shields.io/badge/Python-3.12+-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Apache_2.0-red?style=for-the-badge)
![PyPI](https://img.shields.io/badge/PyPI-python--template--repo-green?style=for-the-badge)

**A robust, production-ready template for modern Python projects using Celeste AI best practices.**

This repository implements best practices for Python development in the Celeste AI ecosystem, providing a solid foundation for building high-quality, maintainable libraries and applications.

---

## 🚀 Get Started

```bash
# Clone and setup
git clone https://github.com/withceleste/python-template-repo.git my-new-project
cd my-new-project
make sync

# Rename package: see [Renaming Checklist](#renaming-checklist)

# Setup environment
cp .env.example .env

# Replace template README
mv README.example.md README.md
```

---

## 📋 Renaming Checklist

After cloning, rename `python_template_repo` to your package name throughout the project:

- [ ] **Directory**: `mv src/python_template_repo src/my_package_name` (already done above)
- [ ] **pyproject.toml**:
  - [ ] Update `name = "python-template-repo"` → `name = "my-package-name"`
  - [ ] Update `packages = ["src/python_template_repo"]` → `packages = ["src/my_package_name"]`
  - [ ] Update `known-first-party = ["python_template_repo"]` → `known-first-party = ["my_package_name"]`
- [ ] **Makefile**:
  - [ ] Update `--cov=python_template_repo` → `--cov=my_package_name`
- [ ] **Python files** (`src/` and `tests/`):
  - [ ] Update all `from python_template_repo import ...` → `from my_package_name import ...`
  - [ ] Update all `import python_template_repo` → `import my_package_name`
- [ ] **Test files**: Update imports in `tests/unit_tests/*.py`

---

## 🛠️ Development

We use a `Makefile` to standardize common development tasks:

| Command | Description |
|---------|-------------|
| `make sync` | Install/update dependencies (using `uv`) |
| `make lint` | Run Ruff linting |
| `make lint-fix` | Run Ruff linting with auto-fix |
| `make format` | Run Ruff formatting |
| `make typecheck` | Run mypy type checking |
| `make test` | Run unit tests with coverage |
| `make integration-test` | Run integration tests (requires external services) |
| `make security` | Run Bandit security scan |
| `make ci` | Run full CI/CD pipeline (lint, format, types, security, tests) |

### Pre-commit Hooks

Install pre-commit hooks to automatically run checks before commits:

```bash
uv run pre-commit install
```

This will run linting, formatting, and type checking automatically on commit.

---

## ✨ Key Features

-   **Package Management**: Built with `uv` for lightning-fast dependency resolution.
-   **Type Safety**: 100% type-checked codebase using strict `mypy` configuration.
-   **Code Quality**: `ruff` for comprehensive linting and formatting.
-   **Testing**: `pytest` with coverage and integration test support.
-   **Security**: `bandit` for security vulnerability scanning.
-   **Architecture**: Implements best practices like Pydantic v2 models, `StrEnum`, and clean interface patterns.
-   **CI/CD**: Ready-to-use configuration for automated testing and checking.

---

## 🤝 Contributing

Please strictly follow our development guidelines:

1.  **Read [`AGENTS.md`](AGENTS.md)** for detailed coding standards and principles.
2.  **Use Conventional Commits** for all commit messages.
3.  **Ensure `make ci` passes** before submitting a PR.

---

## 📄 License

This project is licensed under the Apache 2.0 License - see the [LICENSE](LICENSE) file for details.
