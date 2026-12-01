# === Stage 14: Статусы записей ===
# Project: SwimSplits
from enum import Enum


class SwimStatus(Enum):
    CREATED = "created"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


SWIM_TRANSITIONS = {
    SwimStatus.CREATED: {
        SwimStatus.IN_PROGRESS,
        SwimStatus.CANCELLED,
    },
    SwimStatus.IN_PROGRESS: {
        SwimStatus.COMPLETED,
        SwimStatus.CANCELLED,
    },
    SwimStatus.COMPLETED: set(),
    SwimStatus.CANCELLED: set(),
}


def can_transition(current, target):
    return target in SWIM_TRANSITIONS.get(current, set())


def transition(status, target):
    if not can_transition(status, target):
        raise ValueError(
            f"Нельзя перейти из статуса «{status.value}» в «{target.value}»"
        )
    return target


def describe_status(status):
    return {
        SwimStatus.CREATED: "создан",
        SwimStatus.IN_PROGRESS: "в процессе",
        SwimStatus.COMPLETED: "завершен",
        SwimStatus.CANCELLED: "отменен",
    }.get(status, "неизвестный")
