# Sprint 3 — Eventbrite API provider (primary)

## Goal

Implement API-based event search for “AI events in NYC” using Eventbrite when credentials are present.

## Assumptions

- Eventbrite offers an API that supports event searching with location and keyword.
- Auth uses bearer token (personal token / OAuth token) provided via env var.

## Provider behavior

- If `EVENTBRITE_TOKEN` is set:
  - call Eventbrite search endpoint with query `AI` and location `New York, NY`
  - return events mapped to internal `Event`
- If token missing:
  - provider reports “not configured” (caller can fallback)

## TDD plan

### Integration tests (mocked HTTP)

Use `responses` to mock `requests` calls.

- `tests/integration/test_eventbrite_api_success.py`
  - mock 200 JSON response with 2 events
  - verify mapping: name/date/location/link

- `tests/integration/test_eventbrite_api_unauthorized.py`
  - mock 401/403
  - expect a typed exception (e.g., `AuthError`) or a clean “no results” with warning

- `tests/integration/test_eventbrite_api_rate_limit.py`
  - mock 429
  - expect backoff/exception behavior (documented)

- `tests/integration/test_eventbrite_api_empty_results.py`
  - mock 200 with empty list
  - expect `[]`

### Unit tests

- request-building functions (query params)

## Tasks

1. Research/confirm endpoint and required params (token auth, query, location)
2. Implement `EventbriteApiProvider.search()`
3. Map JSON fields to internal `Event` safely
4. Add meaningful error types and messages

## Definition of Done

- All integration tests pass without real HTTP
- Provider returns stable schema via `Event` model

## Notes

- Keep API base URL in one place.
- Avoid logging secrets.
