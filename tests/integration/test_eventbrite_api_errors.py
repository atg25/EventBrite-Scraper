from __future__ import annotations

import pytest
import responses

from nyc_ai_events.providers.eventbrite_api import (
    EventbriteApiProvider,
    EventbriteAuthError,
    EventbriteNotConfiguredError,
    EventbriteRateLimitError,
    EventbriteServerError,
)


def test_eventbrite_missing_token_raises() -> None:
    provider = EventbriteApiProvider()
    with pytest.raises(EventbriteNotConfiguredError):
        provider.search_nyc_ai_events(limit=5)


@responses.activate
def test_eventbrite_unauthorized_raises(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "badtoken")

    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"error": "unauthorized"},
        status=401,
    )

    provider = EventbriteApiProvider()
    with pytest.raises(EventbriteAuthError):
        provider.search_nyc_ai_events(limit=5)


@responses.activate
def test_eventbrite_rate_limited_raises(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"error": "rate_limited"},
        status=429,
    )

    provider = EventbriteApiProvider()
    with pytest.raises(EventbriteRateLimitError):
        provider.search_nyc_ai_events(limit=5)


@responses.activate
def test_eventbrite_empty_results(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"events": []},
        status=200,
    )

    provider = EventbriteApiProvider()
    events = provider.search_nyc_ai_events(limit=5)
    assert events == []


@responses.activate
def test_eventbrite_server_error_raises(monkeypatch) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    responses.add(
        responses.GET,
        "https://www.eventbriteapi.com/v3/destination/search/",
        json={"error": "server"},
        status=500,
    )

    provider = EventbriteApiProvider(search_paths=("/destination/search/",))
    with pytest.raises(EventbriteServerError):
        provider.search_nyc_ai_events(limit=5)
