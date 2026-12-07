"""Command-line interface for release calendar."""

import argparse
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Optional

from .storage import (
    get_default_path, load_calendar, save_calendar, 
    set_pub_date, get_pub_date, add_event, remove_event, list_events
)
from .date_math import (
    compute_event_date, days_until, format_countdown,
    get_upcoming_events, get_preset_events, apply_presets
)


def cmd_init(args: argparse.Namespace) -> int:
    """Initialize a new release calendar."""
    path = Path(args.file) if args.file else get_default_path()
    if path.exists() and not args.force:
        print(f"Calendar already exists at {path}. Use --force to overwrite.")
        return 1
    
    data = {"pub_date": None, "events": []}
    save_calendar(data, path)
    print(f"Initialized calendar at {path}")
    return 0


def cmd_set_pub(args: argparse.Namespace) -> int:
    """Set the publication date."""
    path = Path(args.file) if args.file else get_default_path()
    
    try:
        pub_date = date.fromisoformat(args.date)
    except ValueError:
        print(f"Invalid date format: {args.date}. Use YYYY-MM-DD.")
        return 1
    
    set_pub_date(pub_date, path)
    print(f"Publication date set to {pub_date.isoformat()}")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    """Add a custom event."""
    path = Path(args.file) if args.file else get_default_path()
    
    pub_date = get_pub_date(path)
    if not pub_date:
        print("No publication date set. Use 'release-cal set-pub YYYY-MM-DD' first.")
        return 1
    
    add_event(args.name, args.offset, args.type, path)
    event_date = compute_event_date(pub_date, args.offset)
    print(f"Added '{args.name}' ({args.type}) for {event_date.isoformat()} (offset: {args.offset:+d} days)")
    return 0


def cmd_presets(args: argparse.Namespace) -> int:
    """Apply standard book launch presets."""
    path = Path(args.file) if args.file else get_default_path()
    
    pub_date = get_pub_date(path)
    if not pub_date:
        print("No publication date set. Use 'release-cal set-pub YYYY-MM-DD' first.")
        return 1
    
    added = apply_presets(path)
    print(f"Applied {added} preset events")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    """List all events with dates and countdowns."""
    path = Path(args.file) if args.file else get_default_path()
    
    pub_date = get_pub_date(path)
    if not pub_date:
        print("No publication date set.")
        return 0
    
    events = get_upcoming_events(path)
    if not events:
        print("No events scheduled.")
        return 0
    
    print(f"Publication date: {pub_date.isoformat()}")
    print()
    
    for event, event_date, countdown in events:
        marker = ">>> " if countdown == 0 else "    "
        countdown_str = format_countdown(countdown)
        type_label = f"[{event['type']}]"
        print(f"{marker}{event_date.isoformat()}  {countdown_str:>12}  {type_label} {event['name']}")
    
    return 0


def cmd_countdown(args: argparse.Namespace) -> int:
    """Show countdown dashboard."""
    path = Path(args.file) if args.file else get_default_path()
    
    pub_date = get_pub_date(path)
    if not pub_date:
        print("No publication date set.")
        return 0
    
    today = date.today()
    pub_countdown = days_until(pub_date, today)
    
    print("=" * 50)
    print("      BOOK RELEASE COUNTDOWN")
    print("=" * 50)
    print(f"Publication date: {pub_date.isoformat()}")
    print(f"Days until launch: {format_countdown(pub_countdown)}")
    print("=" * 50)
    print()
    
    events = get_upcoming_events(path)
    if not events:
        print("No events scheduled. Run 'release-cal presets' to add standard milestones.")
        return 0
    
    # Group by type
    from collections import defaultdict
    by_type = defaultdict(list)
    for event, event_date, countdown in events:
        by_type[event['type']].append((event, event_date, countdown))
    
    type_order = ['preorder', 'arc', 'ad', 'newsletter', 'social', 'pub', 'custom']
    
    for t in type_order:
        if t not in by_type:
            continue
        print(f"\n--- {t.upper()} ---")
        for event, event_date, countdown in sorted(by_type[t], key=lambda x: x[1]):
            status = "✓" if countdown < 0 else ("●" if countdown == 0 else "○")
            countdown_str = format_countdown(countdown)
            print(f"  {status} {event_date.isoformat()}  {countdown_str:>12}  {event['name']}")
    
    # Any remaining custom types
    for t, items in by_type.items():
        if t not in type_order:
            print(f"\n--- {t.upper()} ---")
            for event, event_date, countdown in sorted(items, key=lambda x: x[1]):
                status = "✓" if countdown < 0 else ("●" if countdown == 0 else "○")
                countdown_str = format_countdown(countdown)
                print(f"  {status} {event_date.isoformat()}  {countdown_str:>12}  {event['name']}")
    
    return 0


def cmd_remove(args: argparse.Namespace) -> int:
    """Remove an event by index."""
    path = Path(args.file) if args.file else get_default_path()
    
    events = list_events(path)
    if args.index < 0 or args.index >= len(events):
        print(f"Invalid index: {args.index}. Valid range: 0-{len(events)-1}")
        return 1
    
    removed = events[args.index]
    remove_event(args.index, path)
    print(f"Removed: {removed['name']} (offset: {removed['offset_days']:+d} days)")
    return 0


def main(argv: Optional[list] = None) -> int:
    """Main entry point."""
    parser = argparse.ArgumentParser(
        prog="release-cal",
        description="Book release calendar for indie authors - track preorder, ARC, ads, newsletter, and social milestones"
    )
    parser.add_argument(
        "-f", "--file",
        help="Path to calendar JSON file (default: ./release_calendar.json)"
    )
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # init
    p_init = subparsers.add_parser("init", help="Initialize a new calendar")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing file")
    p_init.set_defaults(func=cmd_init)
    
    # set-pub
    p_pub = subparsers.add_parser("set-pub", help="Set publication date (YYYY-MM-DD)")
    p_pub.add_argument("date", help="Publication date in YYYY-MM-DD format")
    p_pub.set_defaults(func=cmd_set_pub)
    
    # add
    p_add = subparsers.add_parser("add", help="Add a custom event")
    p_add.add_argument("name", help="Event name")
    p_add.add_argument("offset", type=int, help="Days offset from pub date (negative = before)")
    p_add.add_argument("-t", "--type", default="custom", help="Event type (default: custom)")
    p_add.set_defaults(func=cmd_add)
    
    # presets
    p_presets = subparsers.add_parser("presets", help="Apply standard book launch milestones")
    p_presets.set_defaults(func=cmd_presets)
    
    # list
    p_list = subparsers.add_parser("list", help="List all events with dates and countdowns")
    p_list.set_defaults(func=cmd_list)
    
    # countdown
    p_countdown = subparsers.add_parser("countdown", help="Show countdown dashboard")
    p_countdown.set_defaults(func=cmd_countdown)
    
    # remove
    p_remove = subparsers.add_parser("remove", help="Remove an event by index")
    p_remove.add_argument("index", type=int, help="Event index (from 'list' output)")
    p_remove.set_defaults(func=cmd_remove)
    
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())