"""Tests for date math utilities."""

import pytest
from datetime import date, timedelta
from release_calendar.date_math import (
    compute_event_date,
    days_until,
    format_countdown,
    get_preset_events,
)


class TestComputeEventDate:
    """Tests for compute_event_date function."""
    
    def test_negative_offset_before_pub(self):
        """Events before publication have negative offsets."""
        pub = date(2026, 6, 15)
        event_date = compute_event_date(pub, -90)
        assert event_date == date(2026, 3, 17)
    
    def test_zero_offset_is_pub_day(self):
        """Zero offset equals publication date."""
        pub = date(2026, 6, 15)
        event_date = compute_event_date(pub, 0)
        assert event_date == pub
    
    def test_positive_offset_after_pub(self):
        """Events after publication have positive offsets."""
        pub = date(2026, 6, 15)
        event_date = compute_event_date(pub, 30)
        assert event_date == date(2026, 7, 15)
    
    def test_leap_year_february(self):
        """Handles leap year correctly."""
        pub = date(2024, 3, 1)  # 2024 is leap year
        event_date = compute_event_date(pub, -60)
        assert event_date == date(2024, 1, 1)
    
    def test_year_boundary_crossing(self):
        """Handles year boundary correctly."""
        pub = date(2026, 1, 15)
        event_date = compute_event_date(pub, -30)
        assert event_date == date(2025, 12, 16)


class TestDaysUntil:
    """Tests for days_until function."""
    
    def test_future_date_positive(self):
        """Future dates return positive days."""
        target = date(2026, 6, 15)
        from_dt = date(2026, 6, 1)
        assert days_until(target, from_dt) == 14
    
    def test_past_date_negative(self):
        """Past dates return negative days."""
        target = date(2026, 6, 1)
        from_dt = date(2026, 6, 15)
        assert days_until(target, from_dt) == -14
    
    def test_same_date_zero(self):
        """Same date returns zero."""
        target = date(2026, 6, 15)
        from_dt = date(2026, 6, 15)
        assert days_until(target, from_dt) == 0
    
    def test_one_day_difference(self):
        """One day difference returns 1 or -1."""
        target = date(2026, 6, 16)
        from_dt = date(2026, 6, 15)
        assert days_until(target, from_dt) == 1
        
        target = date(2026, 6, 14)
        from_dt = date(2026, 6, 15)
        assert days_until(target, from_dt) == -1


class TestFormatCountdown:
    """Tests for format_countdown function."""
    
    def test_negative_days_ago(self):
        """Negative days shows 'days ago'."""
        assert format_countdown(-5) == "5 days ago"
        assert format_countdown(-1) == "1 days ago"
    
    def test_zero_is_today(self):
        """Zero days shows TODAY."""
        assert format_countdown(0) == "TODAY"
    
    def test_one_day_singular(self):
        """One day uses singular 'day'."""
        assert format_countdown(1) == "1 day"
    
    def test_multiple_days_plural(self):
        """Multiple days uses plural 'days'."""
        assert format_countdown(7) == "7 days"
        assert format_countdown(30) == "30 days"


class TestPresetEvents:
    """Tests for preset events."""
    
    def test_presets_count(self):
        """Should have 13 preset events."""
        presets = get_preset_events()
        assert len(presets) == 13
    
    def test_presets_have_required_fields(self):
        """Each preset has name, offset_days, type."""
        for preset in get_preset_events():
            assert "name" in preset
            assert "offset_days" in preset
            assert "type" in preset
            assert isinstance(preset["offset_days"], int)
    
    def test_preset_types_cover_all_categories(self):
        """Presets cover all expected event types."""
        presets = get_preset_events()
        types = {p["type"] for p in presets}
        expected = {"preorder", "arc", "ad", "newsletter", "social", "pub"}
        assert expected.issubset(types)
    
    def test_key_offsets_present(self):
        """Key standard offsets are present."""
        presets = get_preset_events()
        offsets = {p["offset_days"] for p in presets}
        assert -90 in offsets   # Preorder
        assert -21 in offsets   # ARC
        assert -14 in offsets   # Ad start
        assert -7 in offsets    # Ad boost, newsletter, social
        assert -3 in offsets    # Newsletter 3-day
        assert -1 in offsets    # Final ad push
        assert 0 in offsets     # Pub day, launch newsletter, social
        assert -30 in offsets   # Social teaser start


if __name__ == "__main__":
    pytest.main([__file__, "-v"])