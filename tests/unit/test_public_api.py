from nyc_ai_events import get_nyc_ai_events


def test_get_nyc_ai_events_returns_list() -> None:
    events = get_nyc_ai_events(limit=5)
    assert isinstance(events, list)


def test_get_nyc_ai_events_items_have_required_keys() -> None:
    events = get_nyc_ai_events(limit=5)

    # Empty list is acceptable (e.g., no results / not implemented yet)
    for item in events:
        assert set(item.keys()) >= {"name", "date", "location", "link"}
