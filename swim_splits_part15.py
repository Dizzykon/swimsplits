# === Stage 15: Смена статуса ===
# Project: SwimSplits
from datetime import date


ALLOWED_TRANSITIONS = {
    "planned": {"in_progress", "completed", "cancelled"},
    "in_progress": {"completed", "cancelled"},
    "completed": set(),
    "cancelled": set(),
}


class IllegalTransitionError(ValueError):
    pass


class SwimSession:
    def __init__(self, swim_id, date, style, distance, time, status="planned"):
        self.swim_id = swim_id
        self.date = date
        self.style = style
        self.distance = distance
        self.time = time
        self.status = status

    def transition(self, new_status, reason=None):
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise IllegalTransitionError(
                f"Нельзя перейти из статуса '{self.status}' в статус '{new_status}'"
            )
        if new_status == self.status and reason:
            raise IllegalTransitionError("Статус не изменился")
        self.status = new_status
        self._last_reason = reason

    @property
    def last_reason(self):
        return getattr(self, "_last_reason", None)


if __name__ == "__main__":
    session = SwimSession(1, date(2025, 1, 15), "кроль", 1500, 21.3)
    print(session.status)
    session.transition("in_progress", "начал заплыв")
    print(session.status, session.last_reason)
    session.transition("completed", "побил личный рекорд")
    print(session.status, session.last_reason)

    try:
        session.transition("planned", "ошибка")
    except IllegalTransitionError as exc:
        print(exc)
