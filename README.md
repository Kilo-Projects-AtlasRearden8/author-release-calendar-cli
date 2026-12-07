# Release Calendar

A local-first CLI tool for indie authors to plan and track book release milestones. Manage preorder, ARC distribution, ad campaigns, newsletter sends, and social media posts—all calculated from a single publication date.

**Built by [Asdale Dynamics, LLC](https://asdale-dynamics.com)** — beginner-friendly AI education, books, and practical tools.

## Features

- **Single source of truth**: One publication date drives every milestone
- **Standard presets**: 13 built-in book launch events (preorder, ARC, ads, newsletter, social)
- **Custom events**: Add your own milestones with any offset
- **Countdown dashboard**: Terminal UI showing days until each event
- **Local JSON storage**: Your data stays on your machine, no accounts or cloud
- **Cross-platform**: Runs on Linux, macOS, Windows (Python 3.10+)

## Installation

```bash
pip install release-calendar
```

Or run from source:

```bash
git clone https://github.com/dylanasdale/author-release-calendar-cli
cd author-release-calendar-cli
pip install -e .
```

## Usage

### Quick Start

```bash
# Initialize a calendar in the current directory
release-cal init

# Set your publication date
release-cal set-pub 2026-06-15

# Apply standard book launch milestones
release-cal presets

# View the countdown dashboard
release-cal countdown
```

### Commands

| Command | Description |
|---------|-------------|
| `release-cal init` | Create a new calendar file (`release_calendar.json`) |
| `release-cal set-pub YYYY-MM-DD` | Set the publication date |
| `release-cal presets` | Add 13 standard launch milestones |
| `release-cal add "Event name" -30 --type custom` | Add a custom event (negative = before pub) |
| `release-cal list` | List all events with dates and countdowns |
| `release-cal countdown` | Show grouped countdown dashboard |
| `release-cal remove 2` | Remove event by index (from `list`) |
| `release-cal --help` | Show all commands and options |

### Example Workflow

```bash
$ release-cal init
Initialized calendar at /home/author/mybook/release_calendar.json

$ release-cal set-pub 2026-09-15
Publication date set to 2026-09-15

$ release-cal presets
Applied 13 preset events

$ release-cal countdown
==================================================
      BOOK RELEASE COUNTDOWN
==================================================
Publication date: 2026-09-15
Days until launch: 92 days
==================================================

--- PREORDER ---
  ○ 2026-06-17  90 days  Preorder launch

--- ARC ---
  ○ 2026-08-25  21 days  ARC distribution

--- AD ---
  ○ 2026-09-01  14 days  Ad campaign start
  ○ 2026-09-08  7 days  Ad campaign boost
  ○ 2026-09-14  1 days  Final ad push

--- NEWSLETTER ---
  ○ 2026-09-08  7 days  Newsletter: Launch announcement
  ○ 2026-09-12  3 days  Newsletter: 3-day reminder
  ○ 2026-09-15  TODAY  Newsletter: Launch day

--- SOCIAL ---
  ○ 2026-08-16  30 days  Social: Teaser campaign starts
  ○ 2026-09-01  14 days  Social: Cover reveal
  ○ 2026-09-08  7 days  Social: Countdown begins
  ○ 2026-09-15  TODAY  Social: Launch day posts

--- PUB ---
  ○ 2026-09-15  TODAY  Publication day
```

### Custom Events

Add your own milestones:

```bash
# Podcast interview 2 weeks before launch
release-cal add "Podcast: Indie Author Weekly" -14 --type media

# Local bookstore signing on launch day
release-cal add "Bookstore signing" 0 --type event

# Post-launch promo
release-cal add "Post-launch sale starts" 7 --type promo
```

### Using a Custom Calendar File

```bash
release-cal -f /path/to/mybook_calendar.json set-pub 2026-06-15
release-cal -f /path/to/mybook_calendar.json countdown
```

## Preset Events

| Event | Offset | Type |
|-------|--------|------|
| Preorder launch | -90 days | preorder |
| ARC distribution | -21 days | arc |
| Ad campaign start | -14 days | ad |
| Ad campaign boost | -7 days | ad |
| Final ad push | -1 day | ad |
| Newsletter: Launch announcement | -7 days | newsletter |
| Newsletter: 3-day reminder | -3 days | newsletter |
| Newsletter: Launch day | 0 days | newsletter |
| Social: Teaser campaign starts | -30 days | social |
| Social: Cover reveal | -14 days | social |
| Social: Countdown begins | -7 days | social |
| Social: Launch day posts | 0 days | social |
| Publication day | 0 days | pub |

## Data Storage

All data is stored in a single JSON file (`release_calendar.json` by default):

```json
{
  "pub_date": "2026-09-15",
  "events": [
    {"name": "Preorder launch", "offset_days": -90, "type": "preorder"},
    {"name": "ARC distribution", "offset_days": -21, "type": "arc"}
  ]
}
```

- No external dependencies
- No network calls
- No accounts or API keys
- Easy to backup, version control, or move between machines

## Development

```bash
# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Run with coverage
pytest --cov=release_calendar
```

## License

MIT License — see [LICENSE](LICENSE) for details.

Copyright (c) 2026 Asdale Dynamics, LLC