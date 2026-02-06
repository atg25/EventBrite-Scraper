from __future__ import annotations

from nyc_ai_events.cli import main


def test_cli_no_sources_configured(monkeypatch, capsys) -> None:
    # conftest autouse fixture disables scrape by default; ensure token is absent.
    monkeypatch.delenv("EVENTBRITE_TOKEN", raising=False)
    monkeypatch.setenv("NYC_AI_EVENTS_ENABLE_SCRAPE", "0")

    code = main(["--source", "auto", "--limit", "5"])
    assert code == 2

    err = capsys.readouterr().err
    assert "No sources configured" in err
