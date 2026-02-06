from __future__ import annotations

from pathlib import Path

from nyc_ai_events.providers.eventbrite_scrape import parse_eventbrite_search_html


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


def test_parse_eventbrite_fixture_extracts_events() -> None:
    html = (FIXTURES / "eventbrite_search_results.html").read_text(encoding="utf-8")
    events = parse_eventbrite_search_html(html, limit=10)

    assert len(events) == 2
    assert events[0].name == "AI Meetup NYC"
    assert events[0].location == "Manhattan, New York, NY"
    assert events[0].link.startswith("https://")


def test_parse_eventbrite_no_results_returns_empty() -> None:
    html = (FIXTURES / "eventbrite_no_results.html").read_text(encoding="utf-8")
    events = parse_eventbrite_search_html(html, limit=10)
    assert events == []


def test_parse_eventbrite_changed_dom_returns_empty() -> None:
    html = (FIXTURES / "eventbrite_changed_dom.html").read_text(encoding="utf-8")
    events = parse_eventbrite_search_html(html, limit=10)
    assert events == []


def test_parse_eventbrite_jsonld_extracts_events() -> None:
    html = (FIXTURES / "eventbrite_jsonld_results.html").read_text(encoding="utf-8")
    events = parse_eventbrite_search_html(html, limit=10)

    assert len(events) == 2
    assert events[0].name == "AI for Founders"
    assert events[0].location == "NYC Hub, New York, NY"
    assert events[0].link.startswith("https://")
