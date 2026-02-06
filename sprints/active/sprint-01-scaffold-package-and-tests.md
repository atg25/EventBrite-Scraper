# Sprint 1 — Scaffold package + tests

## Goal

Create a Poetry-managed Python package with `src/` layout, running on PyPy3, with a complete test skeleton and a first failing test (TDD start).

## Deliverables

- Poetry project initialized with `--src`
- `src/nyc_ai_events/__init__.py`
- Initial module skeletons (empty or minimal)
- `pytest` configured and runnable
- Test directories:
  - `tests/unit/`
  - `tests/integration/`
  - `tests/e2e/`

## TDD plan

### First test (unit, expected to fail initially)

- `tests/unit/test_public_api.py`
  - `from nyc_ai_events import get_nyc_ai_events`
  - assert it returns `list`
  - assert items have keys: `name`, `date`, `location`, `link`

### Negative unit tests

- calling with invalid params (if any): expect `ValueError`

## Tasks

1. Initialize Poetry project (modern metadata)
2. Configure Python target to PyPy 3 (document command)
3. Add dependencies:
   - runtime: `requests`, `beautifulsoup4`, `lxml` (or `html.parser` fallback)
   - dev: `pytest`, `pytest-mock`, `responses` (or `respx`)
4. Add basic package structure:
   - `nyc_ai_events/getter.py` (placeholder)
   - `nyc_ai_events/models.py` (placeholder)
5. Configure pytest:
   - `pyproject.toml` `[tool.pytest.ini_options]`
   - keep tests fast; disallow real network by default

## Definition of Done

- `poetry run pytest` executes and shows expected failures only for unimplemented items
- Import path works via `src/` layout
- No formatting/lint requirements yet (optional later)

## Risks / Notes

- PyPy wheels: some dependencies may compile; prefer pure python deps when possible.
- Avoid live HTTP calls during tests.
