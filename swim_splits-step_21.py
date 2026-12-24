# === Stage 21: Личные рекорды ===
# Project: SwimSplits
from datetime import date


class SwimSplit:
    def __init__(self, distance, time_seconds, style):
        self.distance = distance
        self.time_seconds = time_seconds
        self.style = style

    def total_distance(self):
        return sum(s.distance for s in self.segments)

    def total_time(self):
        return sum(s.time_seconds for s in self.segments)

    def pace_per_100(self):
        if self.distance <= 0:
            return 0
        return (self.total_time() / self.total_distance()) * 100


class SwimSession:
    def __init__(self, date, style, distance, time_seconds):
        self.date = date
        self.style = style
        self.distance = distance
        self.time_seconds = time_seconds
        self.segments = []

    def add_segment(self, distance, time_seconds):
        self.segments.append(SwimSplit(distance, time_seconds, self.style))

    def total_distance(self):
        return sum(s.distance for s in self.segments)

    def total_time(self):
        return sum(s.time_seconds for s in self.segments)


class PersonalRecord:
    def __init__(self, distance, style, time_seconds):
        self.distance = distance
        self.style = style
        self.time_seconds = time_seconds

    def is_better(self, session):
        if session.style != self.style:
            return False
        if session.distance != self.distance:
            return False
        return session.time_seconds < self.time_seconds

    def __str__(self):
        return f"{self.style} {self.distance}m: {self.time_seconds}s"


class PersonalRecords:
    def __init__(self):
        self.records = {}

    def _key(self, distance, style):
        return (round(distance, 1), style)

    def add_session(self, session):
        distance = round(session.total_distance(), 1)
        style = session.style
        key = self._key(distance, style)
        current = self.records.get(key)
        if current is None or session.total_time() < current.time_seconds:
            self.records[key] = PersonalRecord(
                distance, style, session.total_time()
            )

    def best_for_style(self, style):
        candidates = [
            r for k, r in self.records.items() if k[1] == style
        ]
        if not candidates:
            return None
        return min(candidates, key=lambda r: r.time_seconds)

    def best_for_distance(self, distance):
        candidates = [
            r for k, r in self.records.items()
            if round(k[0], 1) == distance
        ]
        if not candidates:
            return None
        return min(candidates, key=lambda r: r.time_seconds)

    def all_records(self):
        return sorted(
            self.records.values(),
            key=lambda r: (r.distance, r.style, r.time_seconds),
        )
