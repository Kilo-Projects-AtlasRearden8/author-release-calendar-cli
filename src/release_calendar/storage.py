"""JSON storage for release calendar data."""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from datetime import date


DEFAULT_FILENAME = "release_calendar.json"


def get_default_path() -> Path:
    """Get the default calendar file path in the current working directory."""
    return Path.cwd() / DEFAULT_FILENAME


def load_calendar(path: Optional[Path] = None) -> Dict[str, Any]:
    """Load calendar data from JSON file."""
    file_path = path or get_default_path()
    if not file_path.exists():
        return {"pub_date": None, "events": []}
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Ensure required keys exist
        if "pub_date" not in data:
            data["pub_date"] = None
        if "events" not in data:
            data["events"] = []
        return data
    except (json.JSONDecodeError, OSError):
        return {"pub_date": None, "events": []}


def save_calendar(data: Dict[str, Any], path: Optional[Path] = None) -> None:
    """Save calendar data to JSON file."""
    file_path = path or get_default_path()
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)


def set_pub_date(pub_date: date, path: Optional[Path] = None) -> None:
    """Set the publication date."""
    data = load_calendar(path)
    data["pub_date"] = pub_date.isoformat()
    save_calendar(data, path)


def get_pub_date(path: Optional[Path] = None) -> Optional[date]:
    """Get the publication date."""
    data = load_calendar(path)
    if data["pub_date"]:
        return date.fromisoformat(data["pub_date"])
    return None


def add_event(name: str, offset_days: int, event_type: str = "custom", path: Optional[Path] = None) -> None:
    """Add an event relative to publication date."""
    data = load_calendar(path)
    data["events"].append({
        "name": name,
        "offset_days": offset_days,
        "type": event_type
    })
    save_calendar(data, path)


def remove_event(index: int, path: Optional[Path] = None) -> bool:
    """Remove an event by index (in sorted order)."""
    data = load_calendar(path)
    sorted_events = sorted(data["events"], key=lambda e: e["offset_days"])
    if 0 <= index < len(sorted_events):
        # Find the event in the original list and remove it
        target = sorted_events[index]
        for i, e in enumerate(data["events"]):
            if e["name"] == target["name"] and e["offset_days"] == target["offset_days"] and e["type"] == target["type"]:
                data["events"].pop(i)
                save_calendar(data, path)
                return True
    return False


def list_events(path: Optional[Path] = None) -> list:
    """List all events sorted by offset."""
    data = load_calendar(path)
    return sorted(data["events"], key=lambda e: e["offset_days"])