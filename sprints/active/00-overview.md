# NYC AI Events — Sprint Overview

## Objective

Build a distributable Python package named **nyc_ai_events** that returns a structured list of NYC-based AI events:

- Name
- Date
- Location
- Link

Primary data source is the **Eventbrite API** (when available via token). Fallback is HTML scraping using **BeautifulSoup4**. A last-resort AI-assisted extraction hook exists as a placeholder, but is disabled by default.

## Non-functional requirements

- Dependency management with **Poetry**
- Modern `src/` layout
- Interpreter target: **PyPy 3** (for runtime performance)
- Test strategy: **TDD** with unit, integration, and e2e tests (positive + negative)

## Architecture (planned)

### Core types

- `Event` (dataclass / pydantic-like validation)

### Providers

- `EventbriteApiProvider` (primary)
- `EventbriteScrapeProvider` (fallback)
- `AiFallbackProvider` (placeholder / disabled)

### Orchestrator

- `EventFinder` uses provider chain:
  1. API provider if configured
  2. Scrape provider
  3. AI placeholder (only if explicitly enabled)

### CLI

- `nyc-ai-events` command prints JSON (or table) for quick manual validation.

## Configuration (planned)

- `EVENTBRITE_TOKEN` (string): API token
- `NYC_AI_EVENTS_ENABLE_SCRAPE` (bool-ish): enable scraping fallback (default true)
- `NYC_AI_EVENTS_ENABLE_AI_FALLBACK` (bool-ish): enable AI placeholder (default false)

## Testing policy

- Unit tests: pure functions (parsers, validation, URL normalization)
- Integration tests: provider clients using mocked HTTP responses
- E2E tests: run CLI against mocked network; no live web calls in CI

## Deliverables

- `pyproject.toml` suitable for building wheels/sdist
- `nyc_ai_events` package under `src/`
- Test suite under `tests/` with clear separation
- `.gitignore` appropriate for Poetry/PyPy caches
