# === Stage 63: Роли доступа ===
# Project: LabNotebook
from datetime import datetime


class Reader:
    """Read-only role. Can view experiments and measurements but cannot modify them."""

    def __init__(self, name: str = "reader"):
        self.name = name
        self.roles = {"reader"}

    def can_read(self) -> bool:
        return True

    def can_write(self) -> bool:
        return False


class Editor:
    """Read/write role. Can view and modify experiments and measurements."""

    def __init__(self, name: str = "editor"):
        self.name = name
        self.roles = {"reader", "editor"}

    def can_read(self) -> bool:
        return True

    def can_write(self) -> bool:
        return True


def check_permission(user: Reader | Editor, action: str) -> bool:
    """Return True if the given user is allowed to perform the given action.

    Supported actions: 'read', 'write'. Anything else is denied.
    """
    if action == "read" and user.can_read():
        return True
    if action == "write" and user.can_write():
        return True
    return False


class Experiment:
    """A laboratory experiment with a sample, date and responsible person."""

    def __init__(self, title: str, sample: str, date: str, responsible: str):
        self.title = title
        self.sample = sample
        self.date = date
        self.responsible = responsible
        self.measurements: list[Measurement] = []


class Measurement:
    """A single measurement record belonging to an experiment."""

    def __init__(self, label: str, value: float, unit: str, note: str = ""):
        self.label = label
        self.value = value
        self.unit = unit
        self.note = note
        self.timestamp = datetime.now().isoformat()


def is_authorized(user: Reader | Editor, experiment: Experiment, action: str) -> bool:
    """Check the user's permission and, for writes, verify the responsible person."""
    if not check_permission(user, action):
        return False
    if action == "write":
        return experiment.responsible == user.name
    return True
