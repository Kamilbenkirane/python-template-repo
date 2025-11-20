# Python Development Guidelines

## Technical Specifications

Core technical choices that affect code structure and patterns:

**Package Management:** ALWAYS use `uv` for package management, NEVER `pip` or `poetry`

**Data Models:** ALWAYS use `Pydantic BaseModel v2` for data models, NEVER `dataclass` or `attrs`

**Async Programming:** ALWAYS use `asyncio` with `async`/`await` syntax, NEVER manual event loop manipulation

**Enumerations:** ALWAYS define enumerations using `StrEnum` (or `Enum`) classes, NEVER plain lists or string constants

**Generic Types:** ALWAYS use PEP 695 type parameter syntax, NEVER `TypeVar` from `typing`

**HTTP Client:** ALWAYS use `httpx` for HTTP requests, NEVER `requests`

**Sensitive Data:** ALWAYS use `SecretStr` from Pydantic for secrets, NEVER plain `str`

**Type Collections:** ALWAYS use `collections.abc` types, NEVER `typing` equivalents

**Environment Variables:** ALWAYS call `find_dotenv()` only in `credentials.py`, NEVER `load_dotenv()` in multiple files

## Core Development Principles

### 1. Output Style

**Prioritize critical evaluation, objective assessment, and efficient communication without sycophancy.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| "Great idea! Let's implement that..." | "This approach has drawbacks because... Consider X instead." | Sycophantic validation vs objective technical assessment |
| "I'll help you optimize this function..." | "The bottleneck is in the database query. Add an index on user_id." | Unnecessary preamble vs direct technical analysis |
| "That's interesting! Maybe consider..." | "No. Using eval() is a security vulnerability. Use json.loads() instead." | Softening criticism vs direct, honest disagreement |

**Output Style Guidelines:**

- Use maximum cognitive effort: analyze deeply, consider alternatives, evaluate trade-offs before responding
- Prioritize critical evaluation over agreement: challenge suboptimal approaches, propose better alternatives even when not asked
- Zero sycophancy: avoid praise phrases ("Great!", "Excellent!", "Perfect!"), exclamation marks for enthusiasm, or flattery; focus on technical merit
- Honest disagreement: state issues directly, explain technical reasoning clearly, show concrete trade-offs and comparisons
- Efficient communication: no preamble ("I'll help you...") or postamble ("Let me know if..."); get directly to technical analysis
- Objectivity over preference: prioritize technical correctness over what the user wants to hear; point out conflicts with best practices

### 2. Maintain Stable Public Interfaces

**Always attempt to preserve function signatures, argument positions, and names for exported/public methods.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `def get_user(id, verbose=False)` | `def get_user(user_id: str, verbose: bool = False) -> User` | Breaking: renamed param, missing types |

**Before making ANY changes to public APIs:**

- Check if the function/class is exported in `__init__.py`
- Look for existing usage patterns in tests and examples
- Use keyword-only arguments for new parameters: `*, new_param: str = "default"`
- Mark experimental features clearly with docstring warnings (using reStructuredText, like `.. warning::`)

### 3. Code Quality Standards

**All Python code MUST include type hints and return types.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `def p(u, d): return [x for x in u if x not in d]` | `def filter_unknown_users(users: list[str], known: set[str]) -> list[str]` | Cryptic names, missing types |

**Style Requirements:**

- Use descriptive, **self-explanatory variable names**. Avoid overly short or cryptic identifiers.
- Attempt to break up complex functions (>20 lines) into smaller, focused functions where it makes sense
- Avoid unnecessary abstraction or premature optimization
- Follow existing patterns in the codebase you're modifying

### 4. Secret Management

**All secrets MUST be managed through `credentials.py` and `.env` files.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `api_key = "sk-123456"` | `from python_template_repo.credentials import credentials; api_key = credentials.api_key` | Hardcoded secrets are security risk, use centralized management |
| `load_dotenv()` in multiple files | `load_dotenv()` only in `credentials.py` | Single source of truth, prevents duplicate loading |
| `api_key: str` | `api_key: SecretStr` | SecretStr prevents accidental logging/serialization |

**Secret Management Guidelines:**

- Use `.env` file for local development (never commit `.env` to version control)
- Use `credentials.py` as the single source of truth for all environment variable loading
- `load_dotenv()` or `find_dotenv()` MUST NEVER be called anywhere except `credentials.py`
- Use `SecretStr` from Pydantic for all sensitive fields in `credentials.py`
- Never hardcode secrets in source code, tests, or config files
- Import and use the `credentials` instance from `credentials.py` throughout the codebase

### 5. Docstrings Standards

**Use docstring style appropriate to function complexity (per PEP 257):**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| No docstring | `def has_content(self) -> bool: """Check if artifact has content."""` | Simple function: one-liner sufficient |
| Missing types/Args | `async def process(self, data: str, **options: Unpack[Options]) -> Result: """Process data.\n\nArgs:\n  data: Input data.\n  **options: Processing options.\n"""` | Complex function: full Google-style with Args |

**Guidelines:**

- Simple functions (properties, 0-1 params, obvious behavior): One-line docstring
- Complex functions (public APIs, multiple params, non-obvious): Full Args/Returns/Raises sections
- Types go in function signatures, NOT in docstrings
- Focus on "why" rather than "what" in descriptions
- Use reStructuredText for docstrings to enable rich formatting

### 6. Comments Standards

**Comments should clarify complex logic, not restate obvious code.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `x = x + 1 # Increment x` | `x = x + 1` | Comment states the obvious |
| `if condition: # Check condition` | `if condition: # Handle edge case where ...` | Explain *why*, not *what* |

**Comment Guidelines:**

- Avoid redundant comments that merely rephrase the code.
- Explain *why* a particular approach was taken, especially for non-obvious logic or workarounds.
- Keep comments concise and to the point.
- Update comments when code changes to prevent outdated information.
- Use comments to highlight potential issues, future improvements, or external references.

### 7. DRY (Don't Repeat Yourself)

**ALWAYS reuse code and logic, NEVER duplicate code.**

- Extract common functionality into reusable functions, classes, or modules
- Use inheritance, composition, or helper functions to avoid code duplication
- Refactor duplicated code when patterns emerge across multiple locations

### 8. YAGNI (You Aren't Gonna Need It)

**ALWAYS implement only what's needed, NEVER add features "just in case".**

- Build features when there's a clear, current requirement
- Avoid speculative generality and premature abstraction
- Focus on solving today's problems, not hypothetical future needs

### 9. Separation of Concerns

**ALWAYS separate responsibilities into distinct modules/classes, NEVER mix concerns.**

- Each module/class should have a single, well-defined responsibility
- Keep business logic separate from I/O operations
- Separate data models from processing logic
- Avoid god classes or modules that handle multiple unrelated concerns

### 10. Timelessness

**NEVER write temporal or state-dependent statements. Documentation and code must remain valid regardless of when it's read or used.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `# Currently 823 lines` | `# Use tables for comparisons` | Temporal snapshot vs timeless pattern |
| `# Now 50% faster after refactor` | `# O(n) time complexity` | State-dependent vs technical fact |
| `git commit -m "Reduced code by 20%"` | `git commit -m "Extract shared utility to avoid duplication"` | Before/after comparison vs pattern description |
| Maintain old API for backward compatibility | Remove old API, document breaking change | Unnecessary backward compatibility vs clean break |

**Timelessness Guidelines:**

- NEVER use temporal words: "now", "currently", "after refactor", "before/after", completion percentages, performance improvements
- ALWAYS use: patterns, principles, constraints, technical facts (complexity, requirements)
- Focus on "what" and "why", not "was" and "now"
- NEVER maintain backward compatibility unless it's an explicit breaking change
- When in doubt about backward compatibility, ask the user
- Documentation must remain valid regardless of when it's read

### 11. Git Standards

**ALWAYS follow git workflow best practices, NEVER skip review steps or commit directly to main.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `git commit -m "fix stuff"` | `git commit -m "fix: resolve memory leak in HTTP client"` | Vague message vs clear Conventional Commits format |
| `git checkout -b branch1` | `git checkout -b feat/add-user-authentication` | Generic name vs descriptive branch name |
| Push without checking changes | Check `git status`, read `git diff`, run `make ci` before pushing | Skipping review vs proper workflow |

**Git Workflow Guidelines:**

- Use Conventional Commits format for commit messages (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`)
- Use descriptive branch names following conventions (`feat/`, `fix/`, `docs/`, etc.)
- ALWAYS check `git status` and read `git diff` before committing
- ALWAYS run `make ci` and ensure pre-commit hooks pass before pushing
- Create comprehensive PR descriptions explaining what changed and why
- NEVER commit or push directly to `main` branch

### 12. Testing Requirements

**Every new feature or bugfix MUST be covered by unit tests.**

| ❌ Bad | ✅ Good | Why |
|--------|---------|-----|
| `def test(): assert func() == True` | `def test_function_returns_expected_value() -> None: assert func() == expected` | Descriptive name, type hints, clear assertion |
| `def test(): requests.get("http://api.com")` | `@pytest.mark.integration async def test_api(): ...` | Unit tests avoid network calls, use fixtures/mocks |
| No test for error case | `def test_raises_on_invalid_input() -> None: with pytest.raises(ValueError): ...` | Edge cases and errors must be tested |

**Test Organization:**

- Unit tests: `tests/unit_tests/` (no network calls, use fixtures/mocks)
- Integration tests: `tests/integration_tests/` (network calls permitted)
- Use `pytest` as the testing framework
- Use `pytest-asyncio` for async tests
- Tests must be deterministic (no flaky tests)
- Tests must fail when the logic being tested is broken
