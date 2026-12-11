# === Stage 17: Общая сводка ===
# Project: SwimSplits
from collections import Counter, OrderedDict


class SwimSessionSummary:
    def __init__(self, sessions):
        self.sessions = list(sessions)
        self.total_count = len(self.sessions)
        self.style_distribution = Counter()
        self.latest_sessions = OrderedDict()
        for session in self.sessions:
            self.style_distribution[session.style] += 1
        if self.sessions:
            latest_date = max(s.session_date for s in self.sessions)
            self.latest_sessions = OrderedDict(
                (s.session_date, s)
                for s in self.sessions
                if s.session_date == latest_date
            )

    def total_count(self):
        return len(self.sessions)

    def style_distribution(self):
        return dict(self.style_distribution)

    def latest_sessions(self):
        return list(self.latest_sessions.values())

    def __repr__(self):
        return (
            "SwimSessionSummary("
            f"total={self.total_count}, "
            f"styles={self.style_distribution})"
        )


def build_session_summary(sessions):
    return SwimSessionSummary(sessions)


def style_distribution(sessions):
    return dict(Counter(s.style for s in sessions))


def latest_sessions(sessions):
    if not sessions:
        return []
    latest_date = max(s.session_date for s in sessions)
    return [s for s in sessions if s.session_date == latest_date]


def session_count(sessions):
    return len(sessions)


def summarize_session(sessions):
    return {
        "count": session_count(sessions),
        "by_style": style_distribution(sessions),
        "latest": latest_sessions(sessions),
    }
