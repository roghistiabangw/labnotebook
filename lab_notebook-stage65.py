# === Stage 65: Повторяющиеся напоминания ===
# Project: LabNotebook
import calendar
from datetime import date, timedelta


def next_occurrence(scheduled_date, interval, now=None):
    if now is None:
        now = date.today()
    scheduled_date = scheduled_date.replace(hour=0, minute=0, second=0, microsecond=0)
    now = now.replace(hour=0, minute=0, second=0, microsecond=0)
    delta = scheduled_date - now
    if delta < timedelta(days=1):
        delta += timedelta(days=1)
    if interval == "daily":
        return scheduled_date + timedelta(days=delta.days)
    if interval == "weekly":
        return scheduled_date + timedelta(weeks=delta.days // 7)
    if interval == "monthly":
        year, month, day = scheduled_date.year, scheduled_date.month, scheduled_date.day
        offset = 0
        while True:
            candidate = date(year, month, day + offset)
            if candidate <= now:
                offset += 1
            else:
                return candidate
    raise ValueError("interval must be 'daily', 'weekly', or 'monthly'")


def format_calendar(year, month):
    cal = calendar.Calendar(firstweekday=calendar.MONDAY)
    rows = []
    for week in cal.monthdatescalendar(year, month):
        cells = []
        for d in week:
            if d.year == year and d.month == month:
                cells.append(f"{d.day:<2}")
            else:
                cells.append(f"{d.day:<2}")
        rows.append(" ".join(cells))
    return "\n".join(rows)


def count_occurrences(start_date, end_date, scheduled_date, interval, now=None):
    if now is None:
        now = date.today()
    count = 0
    current = scheduled_date
    while current <= end_date:
        if current >= start_date:
            count += 1
        current = next_occurrence(scheduled_date, interval, now)
    return count
