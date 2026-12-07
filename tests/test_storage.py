"""Tests for storage module."""

import pytest
import tempfile
import os
from pathlib import Path
from datetime import date
from release_calendar.storage import (
    load_calendar,
    save_calendar,
    set_pub_date,
    get_pub_date,
    add_event,
    remove_event,
    list_events,
    get_default_path,
)


class TestStorage:
    """Tests for storage functions."""
    
    def test_load_nonexistent_returns_empty(self):
        """Loading non-existent file returns empty structure."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "nonexistent.json"
            data = load_calendar(path)
            assert data == {"pub_date": None, "events": []}
    
    def test_save_and_load_roundtrip(self):
        """Save and load preserves data."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            original = {"pub_date": "2026-06-15", "events": [{"name": "Test", "offset_days": -30, "type": "custom"}]}
            save_calendar(original, path)
            loaded = load_calendar(path)
            assert loaded == original
    
    def test_set_and_get_pub_date(self):
        """Setting and getting pub date works."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            pub_date = date(2026, 6, 15)
            set_pub_date(pub_date, path)
            assert get_pub_date(path) == pub_date
    
    def test_add_event(self):
        """Adding events works."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            set_pub_date(date(2026, 6, 15), path)
            add_event("ARC send", -21, "arc", path)
            events = list_events(path)
            assert len(events) == 1
            assert events[0]["name"] == "ARC send"
            assert events[0]["offset_days"] == -21
            assert events[0]["type"] == "arc"
    
    def test_list_events_sorted_by_offset(self):
        """Events are sorted by offset."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            set_pub_date(date(2026, 6, 15), path)
            add_event("Late event", 10, "custom", path)
            add_event("Early event", -30, "custom", path)
            add_event("Mid event", -5, "custom", path)
            events = list_events(path)
            assert events[0]["offset_days"] == -30
            assert events[1]["offset_days"] == -5
            assert events[2]["offset_days"] == 10
    
    def test_remove_event(self):
        """Removing event by index works."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            set_pub_date(date(2026, 6, 15), path)
            add_event("Event 1", -30, "custom", path)
            add_event("Event 2", -14, "custom", path)
            add_event("Event 3", 0, "custom", path)
            
            # Remove middle event
            result = remove_event(1, path)
            assert result is True
            events = list_events(path)
            assert len(events) == 2
            assert events[0]["name"] == "Event 1"
            assert events[1]["name"] == "Event 3"
    
    def test_remove_invalid_index(self):
        """Removing invalid index returns False."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            set_pub_date(date(2026, 6, 15), path)
            add_event("Event", -30, "custom", path)
            
            assert remove_event(5, path) is False
            assert remove_event(-1, path) is False
            events = list_events(path)
            assert len(events) == 1
    
    def test_corrupted_json_handled_gracefully(self):
        """Corrupted JSON returns empty structure."""
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "cal.json"
            path.write_text("{ invalid json }")
            data = load_calendar(path)
            assert data == {"pub_date": None, "events": []}


if __name__ == "__main__":
    pytest.main([__file__, "-v"])