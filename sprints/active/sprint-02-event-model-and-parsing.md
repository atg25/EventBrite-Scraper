# Sprint 2 — Event model + parsing

## Goal

Define an internal event model and robust normalization/parsing utilities so all providers output consistent structured data.

## Scope

- `Event` model
- Normalization utilities:
  - date parsing + timezone handling (NYC)
  - location normalization (venue/city/state)
  - URL validation/normalization

## TDD plan

### Unit tests (positive)

- `tests/unit/test_models.py`
  - Create `Event` with valid fields
  - Ensure `.as_dict()` returns required keys

- `tests/unit/test_parse_date.py`
  - parse ISO8601 strings
  - parse common human strings (if needed)

- `tests/unit/test_normalize_url.py`
  - accept https links
  - normalize missing scheme

### Unit tests (negative)

- Missing name/date/link → raises `ValueError` (or a custom `ValidationError`)
- Invalid date string → raises
- Link not a URL → raises

## Tasks

1. Choose modeling approach: dataclasses + manual validation (PyPy-friendly)
2. Implement `Event` with:
   - `name: str`
   - `start: datetime` (timezone-aware)
   - `location: str`
   - `link: str`
3. Implement `Event.to_record()` returning `{name,date,location,link}`
4. Add parsers/validators and satisfy tests

## Definition of Done

- All unit tests pass
- Providers can depend on this model and output schema

## Notes

- Prefer `datetime` with `zoneinfo.ZoneInfo('America/New_York')` on Python 3.9+.
