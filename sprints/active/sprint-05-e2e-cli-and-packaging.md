# Sprint 5 — E2E CLI + packaging

## Goal

Provide an end-to-end runnable CLI and verify packaging/distribution works via Poetry.

## CLI requirements

- Command: `nyc-ai-events`
- Default output: JSON array of `{name,date,location,link}`
- Options:
  - `--limit N`
  - `--source api|scrape|auto`

## TDD plan

### E2E positive

- `tests/e2e/test_cli_success_json.py`
  - run CLI in subprocess
  - mock network (API or scrape)
  - assert valid JSON output with expected fields

### E2E negative

- `tests/e2e/test_cli_no_sources_configured.py`
  - disable scraping, no token
  - expect non-zero exit code + helpful message

## Tasks

1. Add `typer` (or `argparse`) CLI entry point
2. Implement `EventFinder` orchestration
3. Ensure `pyproject.toml` exposes console script
4. Validate `poetry build` creates wheel + sdist

## Definition of Done

- `poetry run nyc-ai-events --limit 5` works locally
- `poetry build` succeeds
- E2E tests pass with mocked network

## Notes

- Prefer `argparse` to minimize dependencies if desired.
