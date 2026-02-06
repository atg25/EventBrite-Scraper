from __future__ import annotations

from datetime import datetime

import responses

from nyc_ai_events.providers.eventbrite_api import EventbriteApiProvider


@responses.activate
def test_eventbrite_api_success_maps_events(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    provider = EventbriteApiProvider()

    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={
            "events": [
                {
                    "name": {"text": "AI in NYC"},
                    "url": "https://www.eventbrite.com/e/123",
                    "start": {"utc": "2026-02-06T23:00:00Z"},
                    "venue": {
                        "address": {
                            "localized_address_display": "Manhattan, New York, NY"
                        }
                    },
                }
            ]
        },
        status=200,
    )

    events = provider.search_nyc_ai_events(limit=5)
    assert len(events) == 1
    assert events[0].name == "AI in NYC"
    assert isinstance(events[0].start, datetime)
    assert events[0].location == "Manhattan, New York, NY"
    assert events[0].link == "https://www.eventbrite.com/e/123"


@responses.activate
def test_eventbrite_api_falls_back_if_destination_missing(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    provider = EventbriteApiProvider(search_paths=("/destination/search/", "/events/search/"))

    # Destination endpoint missing -> 404
    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"error": "not found"},
        status=404,
    )
    # Legacy endpoint succeeds
    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/events/search/",
        json={
            "events": [
                {
                    "name": {"text": "AI in NYC"},
                    "url": "https://www.eventbrite.com/e/123",
                    "start": {"utc": "2026-02-06T23:00:00Z"},
                    "venue": {"address": {"localized_address_display": "NYC"}},
                }
            ]
        },
        status=200,
    )

    events = provider.search_nyc_ai_events(limit=5)
    assert len(events) == 1


@responses.activate
def test_eventbrite_api_retries_post_on_405(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    provider = EventbriteApiProvider(search_paths=("/destination/search/",))

    # GET returns 405
    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"error": "method not allowed"},
        status=405,
    )

    # POST succeeds
    responses.add(
        responses.POST,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={
            "events": [
                {
                    "name": {"text": "AI in NYC"},
                    "url": "https://www.eventbrite.com/e/123",
                    "start": {"utc": "2026-02-06T23:00:00Z"},
                    "venue": {"address": {"localized_address_display": "NYC"}},
                }
            ]
        },
        status=200,
    )

    events = provider.search_nyc_ai_events(limit=5)
    assert len(events) == 1
