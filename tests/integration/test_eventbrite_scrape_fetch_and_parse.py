from __future__ import annotations

from pathlib import Path

import responses

from nyc_ai_events.providers.eventbrite_scrape import EventbriteScrapeProvider


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


@responses.activate
def test_scrape_provider_fetch_and_parse(monkeypatch) -> None:
    monkeypatch.setenv("NYC_AI_EVENTS_ENABLE_SCRAPE", "1")

    html = (FIXTURES / "eventbrite_search_results.html").read_text(encoding="utf-8")

    provider = EventbriteScrapeProvider()

    responses.add(
        responses.GET,
        provider.search_url,
        body=html,
        status=200,
        content_type="text/html",
    )

    events = provider.search_nyc_ai_events(limit=5)
    assert len(events) == 2
