# === Stage 64: Напоминания ===
# Project: LabNotebook
from datetime import date


def add_reminder(experiment, due_date):
    """Attach a due date (and optional note) to an experiment, returning a copy."""
    updated = dict(experiment)
    updated["due_date"] = due_date
    updated["reminder"] = True
    if "reminder_note" not in updated:
        updated["reminder_note"] = ""
    return updated


def list_overdue(experiments, today=None):
    """Return experiments flagged with a reminder whose due date is past."""
    if today is None:
        today = date.today()
    overdue = []
    for exp in experiments:
        if not exp.get("reminder"):
            continue
        due = exp.get("due_date")
        if due is None:
            continue
        if due < today:
            overdue.append(exp)
    return overdue


def list_due_today(experiments, today=None):
    """Return experiments flagged with a reminder whose due date is today."""
    if today is None:
        today = date.today()
    due_today = []
    for exp in experiments:
        if not exp.get("reminder"):
            continue
        due = exp.get("due_date")
        if due == today:
            due_today.append(exp)
    return due_today


def remove_reminder(experiment):
    """Detach any reminder from an experiment, returning a copy."""
    updated = dict(experiment)
    updated.pop("due_date", None)
    updated.pop("reminder", None)
    updated.pop("reminder_note", None)
    return updated


def summarize_reminders(experiments, today=None):
    """Return a compact report of overdue, due-today, and upcoming reminders."""
    if today is None:
        today = date.today()
    overdue = list_overdue(experiments, today)
    due_today = list_due_today(experiments, today)
    upcoming = []
    for exp in experiments:
        if not exp.get("reminder"):
            continue
        due = exp.get("due_date")
        if due is not None and due > today:
            upcoming.append(exp)
    return {
        "today": today,
        "overdue": overdue,
        "due_today": due_today,
        "upcoming": upcoming,
    }


def parse_date(text):
    """Parse a date from text like 'YYYY-MM-DD' or 'DD.MM.YYYY' into a date."""
    if text is None:
        return None
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return date.fromisoformat(text.replace(".", "-"))
        except ValueError:
            continue
    raise ValueError(f"Unrecognized date format: {text!r}")


def format_date(d):
    """Format a date object as 'YYYY-MM-DD', or return the input as-is."""
    if isinstance(d, date):
        return d.isoformat()
    return d
