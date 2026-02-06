from __future__ import annotations

import json

import responses

from nyc_ai_events.cli import main


@responses.activate
def test_cli_success_json_api(monkeypatch, capsys) -> None:
    monkeypatch.setenv("EVENTBRITE_TOKEN", "testtoken")

    responses.add(
        responses.GET,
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

    code = main(["--source", "api", "--limit", "5"])
    assert code == 0

    out = capsys.readouterr().out
    payload = json.loads(out)
    assert isinstance(payload, list)
    assert payload[0]["name"] == "AI in NYC"
    assert payload[0]["location"] == "NYC"
