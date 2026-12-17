# === Stage 19: Месячный отчёт ===
# Project: SwimSplits
from collections import Counter
from datetime import datetime, timezone


def _parse_datetime(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.fromisoformat(value)
    raise ValueError(f"Неверный формат даты: {value!r}")


def _to_timedelta(value):
    if isinstance(value, datetime):
        return value - value.replace(microsecond=0)
    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(value, tz=timezone.utc) - datetime(1970, 1, 1, tzinfo=timezone.utc)
    raise ValueError(f"Неверный формат времени: {value!r}")


def _month_key(date_value):
    return _parse_datetime(date_value).replace(year=date_value.year, month=date_value.month)


def _split_by_style(swim):
    return Counter(swim.get("style") for swim in swim["swims"] if swim.get("style"))


def build_month_report(swims, previous_month_swims=None):
    current_month = _month_key(swims[0]["date"]) if swims else None
    if current_month is None:
        return {"period": None, "summary": None, "comparison": None}

    current = [s for s in swims if _month_key(s["date"]) == current_month]
    previous = previous_month_swims or []
    previous = [s for s in previous if _month_key(s["date"]) == (current_month - __import__("datetime").timedelta(days=30))]

    current_stats = _summarize(current)
    previous_stats = _summarize(previous) if previous else None

    comparison = _compare(current_stats, previous_stats) if previous_stats else None

    return {
        "period": current_month,
        "summary": current_stats,
        "comparison": comparison,
    }


def _summarize(swims):
    total_distance = 0.0
    total_time = datetime.min.replace(tzinfo=timezone.utc)
    per_style = {}
    per_style_distance = {}
    per_style_time = {}
    pr_by_style = {}

    for swim in swims:
        distance = float(swim["distance"])
        total_distance += distance
        swim_time = _to_timedelta(swim["time"])
        total_time += swim_time

        style = swim.get("style")
        if style not in per_style:
            per_style[style] = 0
            per_style_distance[style] = 0.0
            per_style_time[style] = datetime.min.replace(tzinfo=timezone.utc)
        per_style[style] += 1
        per_style_distance[style] += distance
        per_style_time[style] += swim_time

        current_pr = pr_by_style.get(style)
        if current_pr is None or swim_time < current_pr:
            pr_by_style[style] = swim_time

    total_time = total_time - datetime.min.replace(tzinfo=timezone.utc)
    avg_distance = total_distance / len(swims) if swims else 0.0
    avg_time = total_time / len(swims) if swims else datetime.min.replace(tzinfo=timezone.utc)

    return {
        "total_swims": len(swims),
        "total_distance": round(total_distance, 2),
        "total_time": round(total_time.total_seconds(), 2),
        "avg_distance": round(avg_distance, 2),
        "avg_time_seconds": round(avg_time.total_seconds(), 2),
        "styles": per_style,
        "distance_by_style": {k: round(v, 2) for k, v in per_style_distance.items()},
        "time_by_style_seconds": {k: round(v.total_seconds(), 2) for k, v in per_style_time.items()},
        "personal_records": {k: round(v.total_seconds(), 2) for k, v in pr_by_style.items()},
    }


def _compare(current, previous):
    changes = {}
    for key in ("total_swims", "total_distance", "total_time", "avg_distance", "avg_time_seconds"):
        current_value = current.get(key, 0)
        previous_value = previous.get(key, 0)
        delta = current_value - previous_value
        changes[key] = {
            "current": current_value,
            "previous": previous_value,
            "delta": round(delta, 2),
            "percent": round(delta / previous_value * 100, 2) if previous_value else None,
        }
    return changes
