# === Stage 29: Ключевые метрики ===
# Project: LabNotebook
from datetime import date, timedelta


def compute_project_metrics(experiments):
    if not experiments:
        return {
            "total_experiments": 0,
            "total_samples": 0,
            "total_measurements": 0,
            "average_measurements_per_experiment": 0.0,
            "earliest_date": None,
            "latest_date": None,
            "coverage_days": 0,
        }

    sample_names = set()
    measurement_count = 0
    dates = []

    for experiment in experiments:
        sample_names.add(experiment["sample"])
        measurement_count += len(experiment.get("measurements", []))
        if experiment.get("date"):
            dates.append(experiment["date"])

    earliest = min(dates) if dates else None
    latest = max(dates) if dates else None
    coverage = 0
    if earliest and latest:
        coverage = (latest - earliest).days + 1

    average = (measurement_count / len(experiments)) if experiments else 0.0

    return {
        "total_experiments": len(experiments),
        "total_samples": len(sample_names),
        "total_measurements": measurement_count,
        "average_measurements_per_experiment": round(average, 2),
        "earliest_date": earliest,
        "latest_date": latest,
        "coverage_days": coverage,
    }


def print_project_report(metrics):
    print("=" * 40)
    print("        LABNOTEBOOK PROJECT REPORT")
    print("=" * 40)

    print(f"Total experiments    : {metrics['total_experiments']}")
    print(f"Distinct samples     : {metrics['total_samples']}")
    print(f"Total measurements   : {metrics['total_measurements']}")
    print(f"Avg per experiment   : {metrics['average_measurements_per_experiment']}")

    if metrics["earliest_date"]:
        print(f"Earliest date        : {metrics['earliest_date']}")
        print(f"Latest date          : {metrics['latest_date']}")
        print(f"Coverage             : {metrics['coverage_days']} days")
    else:
        print("Date range           : (no data)")

    print("=" * 40)
