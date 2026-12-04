# === Stage 41: Миграции схемы ===
# Project: LabNotebook
from datetime import date


SCHEMA_VERSION = 41


def _migrate_experiment_to_latest(exp):
    if exp.get("sample") is None:
        exp["sample"] = "unknown"
    return exp


def _normalize_date_value(raw):
    if isinstance(raw, date):
        return raw.isoformat()
    if isinstance(raw, str):
        try:
            return date.fromisoformat(raw)
        except ValueError:
            return None
    return None


def _migrate_experiment_dates(exp):
    exp["date"] = _normalize_date_value(exp.get("date"))
    return exp


def _migrate_experiment_metadata(exp):
    if "responsible" not in exp or exp.get("responsible") is None:
        exp["responsible"] = "unassigned"
    return exp


def _migrate_measurement_observations(measurement):
    observations = list(measurement.get("observations", []))
    normalized = []
    for obs in observations:
        normalized.append(_normalize_date_value(obs.get("timestamp")))
    measurement["observations"] = normalized
    return measurement


def _migrate_measurement_baseline(measurement):
    baseline = measurement.get("baseline")
    if baseline is None:
        measurement["baseline"] = 0.0
    elif isinstance(baseline, dict) and "value" not in baseline:
        baseline["value"] = 0.0
    return measurement


def migrate_experiment_v40_to_v41(exp):
    return (
        _migrate_experiment_to_latest(exp)
        >> _migrate_experiment_dates(exp)
        >> _migrate_experiment_metadata(exp)
    )


def migrate_measurement_v40_to_v41(measurement):
    return (
        _migrate_measurement_observations(measurement)
        >> _migrate_measurement_baseline(measurement)
    )


def apply_experiment_migration(experiments):
    for exp in experiments:
        migrate_experiment_v40_to_v41(exp)
    return experiments


def apply_measurement_migrations(measurements):
    for measurement in measurements:
        migrate_measurement_v40_to_v41(measurement)
    return measurements
