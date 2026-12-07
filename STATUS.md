# Build Status

## What Was Built

A Python CLI tool (`release-cal`) for indie authors to plan and track book release milestones. The tool calculates all events from a single publication date and stores data locally in JSON.

### Core Features Implemented

1. **Calendar initialization** (`release-cal init`) - Creates `release_calendar.json` in current directory
2. **Publication date setting** (`release-cal set-pub YYYY-MM-DD`) - Single source of truth for all milestones
3. **Standard presets** (`release-cal presets`) - 13 built-in book launch events:
   - Preorder launch (-90 days)
   - ARC distribution (-21 days)
   - Ad campaign start/boost/final push (-14, -7, -1 days)
   - Newsletter: announcement/3-day/launch day (-7, -3, 0 days)
   - Social: teaser/cover reveal/countdown/launch day (-30, -14, -7, 0 days)
   - Publication day (0 days)
4. **Custom events** (`release-cal add "name" OFFSET --type TYPE`) - Add any milestone with custom offset
5. **List view** (`release-cal list`) - All events sorted by date with countdowns
6. **Countdown dashboard** (`release-cal countdown`) - Grouped by type with visual status indicators
7. **Event removal** (`release-cal remove INDEX`) - Remove by sorted list index

### Technical Details

- **Language**: Python 3.10+
- **Storage**: Single JSON file (`release_calendar.json`), local-first, no cloud
- **Dependencies**: Standard library only (no external runtime dependencies)
- **Packaging**: `pyproject.toml` with setuptools, entry point `release-cal`
- **Testing**: 25 unit tests covering date math and storage (all passing)

### Files Created

```
author-release-calendar-cli/
├── idea.md                 # Product idea evaluation (VERDICT: BUILD)
├── README.md               # Documentation with Usage section
├── LICENSE                 # MIT License (Copyright (c) 2026 Asdale Dynamics, LLC)
├── pyproject.toml          # Package configuration
├── src/
│   └── release_calendar/
│       ├── __init__.py     # Package exports
│       ├── cli.py          # Command-line interface
│       ├── storage.py      # JSON storage layer
│       └── date_math.py    # Date calculation utilities
└── tests/
    ├── test_date_math.py   # 17 tests for date math
    └── test_storage.py     # 8 tests for storage
```

## How to Run

```bash
# Install from source
cd author-release-calendar-cli
python3 -m venv .venv
.venv/bin/pip install -e .

# Quick start
.venv/bin/release-cal init
.venv/bin/release-cal set-pub 2026-09-15
.venv/bin/release-cal presets
.venv/bin/release-cal countdown
```

## Verification Results

- ✅ All 25 unit tests pass (`pytest -v`)
- ✅ CLI installs and runs correctly (`release-cal --help`)
- ✅ Full workflow tested: init → set-pub → presets → countdown → add → list → remove
- ✅ Date math verified: negative/positive offsets, leap years, year boundaries
- ✅ Storage verified: save/load roundtrip, corrupted JSON handling, sorted listing
- ✅ MIT LICENSE with correct copyright: "Copyright (c) 2026 Asdale Dynamics, LLC"
- ✅ README includes Usage section with copy-paste commands
- ✅ Git initialized with clean commits (no co-author trailers)

## Known Gaps

1. **No config file support** - Only single JSON file in CWD or explicit `-f` path
2. **No export/import** - Cannot export to iCal, CSV, or other formats
3. **No recurring events** - Only one-time offsets from publication date
4. **No timezone awareness** - Uses local date only (sufficient for day-level planning)
5. **No interactive mode** - All operations via CLI flags
6. **No shell completions** - No bash/zsh/fish completion scripts
7. **Python 3.10+ required** - Uses modern typing features

These gaps are intentional for MVP scope. The tool is functional for its core purpose: helping indie authors visualize and track book launch milestones from a single publication date.