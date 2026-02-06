from __future__ import annotations

import sys
from pathlib import Path

import pytest


# Make src/ layout importable when running tests without Poetry installed.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
	sys.path.insert(0, str(SRC_ROOT))


@pytest.fixture(autouse=True)
def _disable_networkish_sources_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
	"""Keep unit/integration tests deterministic.

	Tests can override these explicitly via monkeypatch.
	"""
	monkeypatch.setenv("NYC_AI_EVENTS_ENABLE_SCRAPE", "0")
	monkeypatch.setenv("NYC_AI_EVENTS_ENABLE_AI_FALLBACK", "0")


# Test configuration hooks will be added as providers are implemented.
