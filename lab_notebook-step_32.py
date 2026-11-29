# === Stage 32: Что требует внимания ===
# Project: LabNotebook
from datetime import date


def _parse_date(value):
    if isinstance(value, date):
        return value
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    for layout in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y"):
        try:
            return date.fromisoformat(text[:10])
        except ValueError:
            continue
    return None


def _needs_attention(entry, today):
    reasons = []
    if not entry.get("title"):
        reasons.append("empty title")
    if not entry.get("responsible"):
        reasons.append("no responsible")
    if entry.get("status") in ("pending", "in_progress"):
        deadline = _parse_date(entry.get("deadline"))
        if deadline and deadline < today:
            reasons.append("overdue")
        if not deadline:
            reasons.append("no deadline")
    return reasons


def summarize_attention(records, today=None):
    if today is None:
        today = date.today()
    overdue = []
    stuck = []
    incomplete = []
    for record in records:
        reasons = _needs_attention(record, today)
        if "overdue" in reasons:
            overdue.append(record)
        if "no deadline" in reasons or record.get("status") == "stuck":
            stuck.append(record)
        if reasons:
            incomplete.append((record, reasons))
    return {
        "overdue": overdue,
        "stuck": stuck,
        "incomplete": incomplete,
    }
