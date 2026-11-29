# === Stage 31: Активность по дням недели ===
# Project: LabNotebook
from collections import Counter


def week_activity_map(experiments):
    """Return a text map of weekly activity by day of week."""
    day_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    counts = Counter()
    for exp in experiments:
        try:
            date = exp["date"]
            day = date.split("-")[2]
            day = day.replace(".", "").strip()
            counts[day] += 1
        except (KeyError, IndexError, ValueError):
            continue

    lines = ["Activity by day of week:", "=" * 25]
    for day in day_order:
        value = counts.get(day, 0)
        bar = "#" * value
        lines.append(f"{day:<10} {value:>3}  {bar}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"name": "Sample 1", "sample": "A", "date": "2024-01-01", "owner": "U1"},
        {"name": "Sample 2", "sample": "B", "date": "2024-01-02", "owner": "U2"},
        {"name": "Sample 3", "sample": "C", "date": "2024-01-03", "owner": "U1"},
    ]
    print(week_activity_map(sample))
