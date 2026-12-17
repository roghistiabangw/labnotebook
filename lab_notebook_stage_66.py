# === Stage 66: Ближайшая неделя ===
# Project: LabNotebook
from datetime import date, timedelta


def group_measurements_by_days(measurements, start_date):
    """Group measurements by day for the next 7 days starting from start_date.

    Args:
        measurements: iterable of measurement records. Each record must expose
            an attribute or index 'date' holding a date-like object (e.g.
            datetime.date) and any other fields you want to carry along.
        start_date: the first day of the planning window (datetime.date).

    Returns:
        A list of 7 days (datetime.date) in ascending order. For every day in
        the window the returned element is a list of measurement records whose
        date is that day. Days without measurements yield an empty list.
    """
    window = [start_date + timedelta(days=i) for i in range(7)]
    grouped = {day: [] for day in window}
    for measurement in measurements:
        day = getattr(measurement, "date", None)
        if day is None:
            continue
        if day in grouped:
            grouped[day].append(measurement)
    return [grouped[day] for day in window]


def format_schedule(measurements, start_date):
    """Build a human-readable 7-day measurement schedule string.

    Args:
        measurements: iterable of measurement records as described above.
        start_date: the first day of the planning window (datetime.date).

    Returns:
        A multi-line string. Each non-empty day produces a header line
        "Day <n>: <date> (k measurement(s))" followed by one line per
        measurement. Days without measurements are omitted entirely.
    """
    grouped = group_measurements_by_days(measurements, start_date)
    lines = []
    for index, day_records in enumerate(grouped, start=1):
        if not day_records:
            continue
        lines.append(f"Day {index}: {day_records[0].date} "
                     f"({len(day_records)} measurement(s))")
        for measurement in day_records:
            label = getattr(measurement, "id", None) or measurement
            lines.append(f"  - {label}")
    return "\n".join(lines)
