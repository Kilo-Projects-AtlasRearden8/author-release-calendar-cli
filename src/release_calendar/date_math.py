"""Date math utilities for release calendar."""

from datetime import date, timedelta
from typing import List, Tuple, Optional
from .storage import get_pub_date, list_events


def compute_event_date(pub_date: date, offset_days: int) -> date:
    """Compute the absolute date for an event given its offset from pub date.
    
    Negative offsets are before publication, positive after.
    """
    return pub_date + timedelta(days=offset_days)


def days_until(target_date: date, from_date: Optional[date] = None) -> int:
    """Calculate days until target date from from_date (default: today)."""
    if from_date is None:
        from_date = date.today()
    delta = target_date - from_date
    return delta.days


def format_countdown(days: int) -> str:
    """Format a countdown string."""
    if days < 0:
        return f"{abs(days)} days ago"
    elif days == 0:
        return "TODAY"
    elif days == 1:
        return "1 day"
    else:
        return f"{days} days"


def get_upcoming_events(path: Optional[str] = None) -> List[Tuple[dict, date, int]]:
    """Get all events with their computed dates and countdowns."""
    from pathlib import Path
    p = Path(path) if path else None
    
    pub_date = get_pub_date(p)
    if not pub_date:
        return []
    
    events = list_events(p)
    today = date.today()
    results = []
    
    for event in events:
        event_date = compute_event_date(pub_date, event["offset_days"])
        countdown = days_until(event_date, today)
        results.append((event, event_date, countdown))
    
    return results


def get_preset_events() -> List[dict]:
    """Get the standard book launch preset events."""
    return [
        {"name": "Preorder launch", "offset_days": -90, "type": "preorder"},
        {"name": "ARC distribution", "offset_days": -21, "type": "arc"},
        {"name": "Ad campaign start", "offset_days": -14, "type": "ad"},
        {"name": "Ad campaign boost", "offset_days": -7, "type": "ad"},
        {"name": "Final ad push", "offset_days": -1, "type": "ad"},
        {"name": "Newsletter: Launch announcement", "offset_days": -7, "type": "newsletter"},
        {"name": "Newsletter: 3-day reminder", "offset_days": -3, "type": "newsletter"},
        {"name": "Newsletter: Launch day", "offset_days": 0, "type": "newsletter"},
        {"name": "Social: Teaser campaign starts", "offset_days": -30, "type": "social"},
        {"name": "Social: Cover reveal", "offset_days": -14, "type": "social"},
        {"name": "Social: Countdown begins", "offset_days": -7, "type": "social"},
        {"name": "Social: Launch day posts", "offset_days": 0, "type": "social"},
        {"name": "Publication day", "offset_days": 0, "type": "pub"},
    ]


def apply_presets(path: Optional[str] = None) -> int:
    """Apply preset events to calendar. Returns number of events added."""
    from pathlib import Path
    from .storage import load_calendar, save_calendar
    
    p = Path(path) if path else None
    data = load_calendar(p)
    
    # Check which presets already exist (by name + offset)
    existing = {(e["name"], e["offset_days"]) for e in data["events"]}
    presets = get_preset_events()
    
    added = 0
    for preset in presets:
        key = (preset["name"], preset["offset_days"])
        if key not in existing:
            data["events"].append(preset)
            added += 1
    
    save_calendar(data, p)
    return added