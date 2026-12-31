# === Stage 24: Календарная сетка ===
# Project: SwimSplits
from datetime import date, timedelta


def render_swim_calendar(year, month, splits):
    first_day = date(year, month, 1)
    last_day = first_day.replace(day=1) + timedelta(days=32) - timedelta(days=1)
    grid = []
    day = first_day
    while day <= last_day:
        row = []
        while day <= last_day:
            entry = _lookup_day(splits, day)
            row.append(_cell(day, entry))
            day += timedelta(days=1)
        grid.append(row)
    return _format_grid(grid)


def _lookup_day(splits, day):
    return next((s for s in splits if s.date == day), None)


def _cell(day, entry):
    if not entry:
        return f"{day:02d}"
    return f"{day:02d} {entry.style} {entry.distance} {entry.time}"


def _format_grid(grid):
    lines = []
    for row in grid:
        lines.append(" | ".join(cell for cell in row))
    return "\n".join(lines)
