from __future__ import annotations

from pathlib import Path

import responses

from nyc_ai_events.getter import get_nyc_ai_events
from nyc_ai_events.providers.eventbrite_scrape import EventbriteScrapeProvider


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


@responses.activate
def test_getter_source_api_falls_back_to_scrape_on_5xx(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")
    monkeypatch.setenv("NYC_AI_EVENTS_ENABLE_SCRAPE", "1")

    # API returns 500
    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"error": "server"},
        status=500,
    )

    # Scrape returns fixture
    html = (FIXTURES / "eventbrite_search_results.html").read_text(encoding="utf-8")
    responses.add(
        responses.GET,
        EventbriteScrapeProvider().search_url,
        body=html,
        status=200,
        content_type="text/html",
    )

    events = get_nyc_ai_events(limit=2, source="api")
    assert len(events) == 2
    assert events[0]["name"] == "AI Meetup NYC"
