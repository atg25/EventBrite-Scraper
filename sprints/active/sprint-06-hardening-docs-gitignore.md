# Sprint 6 — Hardening + docs + gitignore

## Goal

Finish docs, repository hygiene, and “worst-case” AI fallback placeholder.

## AI fallback (placeholder)

- Provide `ai_extract_events(html: str) -> list[Event]` stub.
- Default behavior: raise `NotImplementedError` unless explicitly enabled.
- Document how a future implementation could call an LLM.

## Docs

- `README.md`:
  - install
  - configure `EVENTBRITE_TOKEN`
  - run CLI
  - run tests
  - build package

## .gitignore requirements (Poetry/PyPy)

- ignore virtualenvs: `.venv/`
- ignore caches: `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`
- ignore PyPy bytecode/caches: `*.pypy*` (conservative), `*.pyc`, `*.pyo`
- ignore build artifacts: `dist/`, `build/`, `*.egg-info/`
- ignore coverage: `.coverage`, `htmlcov/`

## TDD plan

- Unit test ensures AI fallback is off by default
- Unit test ensures enabling AI fallback without impl fails predictably

## Definition of Done

- Docs are accurate and runnable
- `.gitignore` prevents common Poetry/Python/PyPy noise
- All tests pass
