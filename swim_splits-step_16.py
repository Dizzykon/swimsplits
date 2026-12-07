# === Stage 16: История изменений ===
# Project: SwimSplits
import datetime


class SwimChange:
    def __init__(self, field, value, old_value, note, changed_at):
        self.field = field
        self.value = value
        self.old_value = old_value
        self.note = note
        self.changed_at = changed_at

    def to_dict(self):
        return {
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.value,
            "note": self.note,
            "changed_at": self.changed_at,
        }

    def __repr__(self):
        return (
            f"SwimChange({self.field}: {self.old_value} -> {self.value} "
            f"@ {self.changed_at}, note={self.note!r})"
        )


class SwimHistory:
    def __init__(self):
        self.changes = []

    def add(self, field, old_value, new_value, note=""):
        if old_value == new_value:
            return
        changed_at = datetime.datetime.now()
        self.changes.append(
            SwimChange(field, new_value, old_value, note, changed_at)
        )

    def append(self, change):
        self.changes.append(change)

    def clear(self):
        self.changes.clear()

    def get(self, index):
        return self.changes[index]

    def find(self, field):
        return [c for c in self.changes if c.field == field]

    def summary(self):
        return [
            f"{c.field}: {c.old_value} -> {c.value} ({c.changed_at})"
            for c in self.changes
        ]
