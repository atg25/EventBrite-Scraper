# Sprint 4 — BeautifulSoup4 scraping fallback

## Goal

Provide a robust fallback that scrapes public Eventbrite (or other public listing) pages to find NYC AI events when API is unavailable.

## Constraints

- Scraping can break; keep logic isolated.
- Tests must be deterministic (no live fetch).

## TDD plan

### Fixtures

- Add HTML fixtures under `tests/fixtures/` representing:
  - normal results page
  - page with no results
  - changed DOM (missing expected selectors)

### Unit tests (parsing HTML)

- `tests/unit/test_scrape_parse_results.py`
  - parse fixture HTML and extract events
  - ensure required fields

### Integration tests (mocked HTTP)

- `tests/integration/test_scrape_fetch_and_parse.py`
  - mock GET returning fixture HTML

### Negative tests

- If selectors missing, return `[]` and provide a warning object, OR raise `ScrapeChangedError` (decide and document)

## Tasks

1. Identify a stable URL for “AI events NYC” search
2. Implement fetcher with `requests` + headers
3. Implement parser with BeautifulSoup4
4. Convert parsed items into `Event`

## Definition of Done

- Parsing works against fixtures
- Network is mocked in tests
- Provider chain can fall back to scraping cleanly

## Notes

- Prefer `lxml` parser when available, otherwise `html.parser`.
- Be polite with timeouts and user-agent.
