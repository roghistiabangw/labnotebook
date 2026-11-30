# === Stage 33: Рекомендации ===
# Project: LabNotebook
from datetime import datetime, timedelta


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if value is None:
        return None
    try:
        return datetime.fromisoformat(str(value).strip())
    except ValueError:
        return None


def _now():
    return datetime.now()


def _count_measurements(experiments):
    total = 0
    for experiment in experiments:
        total += len(experiment.get("measurements", []))
    return total


def _days_since_last_experiment(experiments):
    now = _now()
    last = None
    for experiment in experiments:
        date = _parse_date(experiment.get("date"))
        if date and (last is None or date > last):
            last = date
    if last is None:
        return None
    return (now - last).days


def _stagnation_days_threshold(experiments):
    if len(experiments) == 0:
        return 7
    return max(0, _days_since_last_experiment(experiments) - 14)


def next_action(experiments, samples=None):
    """Return a short recommendation based on the current data state."""
    if not isinstance(experiments, list):
        raise TypeError("experiments must be a list of experiment dicts")

    if len(experiments) == 0:
        if samples is None or len(samples) == 0:
            return "Initialize the journal: add the first experiment."
        return "Create the first experiment from the available samples."

    total_measurements = _count_measurements(experiments)
    idle_days = _days_since_last_experiment(experiments)
    threshold = _stagnation_days_threshold(experiments)

    if total_measurements == 0:
        return "Record measurements for existing experiments."

    if idle_days is not None and idle_days >= threshold:
        return "No recent activity; schedule a new experiment."

    return "Data state is healthy; continue routine observations."


def _group_experiments_by_owner(experiments):
    owners = {}
    for experiment in experiments:
        owner = experiment.get("responsible")
        if owner is None:
            owner = "unassigned"
        owners.setdefault(owner, []).append(experiment)
    return owners


def _overdue_experiments(experiments):
    now = _now()
    overdue = []
    for experiment in experiments:
        due = _parse_date(experiment.get("due_date"))
        if due and due < now:
            overdue.append(experiment)
    return overdue


def next_action_per_owner(experiments):
    """Return per-owner recommendations derived from the current data state."""
    owners = _group_experiments_by_owner(experiments)
    recommendations = {}

    for owner, group in owners.items():
        overdue = _overdue_experiments(group)
        if overdue:
            recommendations[owner] = "Review %d overdue experiment(s)." % len(overdue)
        else:
            recommendations[owner] = "No overdue items; keep monitoring."

    return recommendations


def summarize(experiments):
    """Return a compact summary of the current data state."""
    total_experiments = len(experiments)
    total_measurements = _count_measurements(experiments)
    idle_days = _days_since_last_experiment(experiments)

    summary = {
        "experiments": total_experiments,
        "measurements": total_measurements,
        "last_experiment_idle_days": idle_days,
        "stale": idle_days is not None and idle_days >= _stagnation_days_threshold(experiments),
    }
    return summary
