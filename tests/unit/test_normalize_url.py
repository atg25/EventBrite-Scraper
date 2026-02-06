from __future__ import annotations

import pytest

from nyc_ai_events.parsing import normalize_url


def test_normalize_url_adds_scheme() -> None:
    assert normalize_url("example.com/abc") == "https://example.com/abc"


def test_normalize_url_keeps_https() -> None:
    assert normalize_url("https://example.com/abc") == "https://example.com/abc"


@pytest.mark.parametrize("bad", ["", "not a url", "http://", "//missing-scheme.com"]) 
def test_normalize_url_rejects_bad_urls(bad: str) -> None:
    with pytest.raises(ValueError):
        normalize_url(bad)
