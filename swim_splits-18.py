# === Stage 18: Недельный отчёт ===
# Project: SwimSplits
from datetime import datetime, timedelta


def _parse_date(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d", "%d %b %Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Неверный формат даты: {value!r}")


def _week_range(reference):
    if isinstance(reference, str):
        reference = _parse_date(reference)
    start = reference.isocalendar()[1]
    if start < 1:
        start = 1
    elif start > 52:
        start = 52
    monday = reference - timedelta(days=reference.weekday())
    saturday = monday + timedelta(days=6)
    return monday, saturday


def _group_by_week(swims):
    buckets = {}
    for swim in swims:
        week_monday, _ = _week_range(swim["date"])
        buckets.setdefault(week_monday, []).append(swim)
    return buckets


def _summary_line(swims):
    total_distance = sum(swim["distance"] for swim in swims)
    total_time = sum(swim["time"] for swim in swims)
    count = len(swims)
    return f"Заплывов: {count} | Дистанция: {total_distance:.0f} м | " \
           f"Время: {total_time:.1f} мин"


def _best_split(swims):
    best = min(swims, key=lambda s: s["time"]) if swims else None
    if best is None:
        return "-"
    return f"{best['style']} {best['distance']:.0f} м за {best['time']:.1f} мин"


def _format_time(minutes, seconds):
    total = int(minutes) * 60 + int(seconds)
    return f"{total // 60:02d}:{total % 60:02d}"


def render_weekly_report(swims, reference=None):
    if reference is None:
        reference = datetime.now().date()
    monday, saturday = _week_range(reference)
    buckets = _group_by_week(swims)
    lines = []
    lines.append(f"Недельный отчёт за {monday} — {saturday}")
    lines.append("=" * 52)
    lines.append("")

    for swim in sorted(swims, key=lambda s: s["date"]):
        if not (monday <= swim["date"] <= saturday):
            continue
        style = swim["distance"]
        splits = [seg["time"] for seg in swim["segments"]]
        total = sum(splits)
        avg = total / len(splits) if splits else 0
        lines.append(f"Дата: {swim['date']}")
        lines.append(f"Стиль: {style}")
        lines.append(f"Дистанция: {swim['distance']:.0f} м")
        lines.append("Отрезки:")
        header = "  |  ".join(f"Отрезок {i}" for i in range(1, len(splits) + 1))
        lines.append(header)
        lines.append("  |".join(f"{_format_time(splits[i - 1], 0)}" for i in range(1, len(splits) + 1)))
        lines.append(f"Время: {_format_time(swim['time'], 0)}")
        lines.append("")

    lines.append("-" * 52)
    lines.append(_summary_line(swims))
    lines.append(_best_split(swims))
    lines.append("=" * 52)
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {
            "date": "2024-06-08",
            "style": "Плавание на спине",
            "distance": 1500,
            "time": 21.5,
            "segments": [180, 175, 182, 178, 185, 180],
        },
        {
            "date": "2024-06-09",
            "style": "Кроль",
            "distance": 200,
            "time": 2.8,
            "segments": [140, 155],
        },
    ]
    print(render_weekly_report(sample))
