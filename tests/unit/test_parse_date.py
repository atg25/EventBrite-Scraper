from __future__ import annotations

from datetime import datetime

import pytest

from nyc_ai_events.parsing import parse_start_datetime


def test_parse_iso8601_zulu() -> None:
    dt = parse_start_datetime("2026-02-06T23:00:00Z")
    assert dt.tzinfo is not None


def test_parse_iso8601_offset() -> None:
    dt = parse_start_datetime("2026-02-06T18:00:00-05:00")
    assert dt.tzinfo is not None


def test_parse_naive_date_time_defaults_to_nyc() -> None:
    dt = parse_start_datetime("2026-02-06 18:00")
    assert dt.tzinfo is not None


def test_parse_datetime_passthrough() -> None:
    original = datetime.fromisoformat("2026-02-06T18:00:00+00:00")
    dt = parse_start_datetime(original)
    assert dt is original


@pytest.mark.parametrize("bad", ["not-a-date", "2026-99-99", ""]) 
def test_parse_bad_date_raises(bad: str) -> None:
    with pytest.raises(ValueError):
        parse_start_datetime(bad)
