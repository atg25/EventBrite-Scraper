from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

import pytest

from nyc_ai_events.models import Event


def test_event_to_record_has_required_keys() -> None:
    start = datetime(2026, 2, 6, 19, 0, tzinfo=ZoneInfo("America/New_York"))
    event = Event(
        name="AI Meetup NYC",
        start=start,
        location="New York, NY",
        link="https://www.eventbrite.com/e/example",
    )

    record = event.to_record()
    assert set(record.keys()) == {"name", "date", "location", "link"}
    assert record["name"] == "AI Meetup NYC"
    assert isinstance(record["date"], str)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"name": "", "location": "NYC", "link": "https://x.com"},
        {"name": "X", "location": "", "link": "https://x.com"},
        {"name": "X", "location": "NYC", "link": ""},
    ],
)
def test_event_rejects_missing_fields(kwargs: dict) -> None:
    start = datetime(2026, 2, 6, 19, 0, tzinfo=ZoneInfo("America/New_York"))
    with pytest.raises(ValueError):
        Event(start=start, **kwargs)
