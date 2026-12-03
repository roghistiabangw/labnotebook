# === Stage 40: Восстановление из копии ===
# Project: LabNotebook
import json
import os

BACKUP_PATH = os.path.join("labnotebook", "backup.json")

REQUIRED_KEYS = ["experiments", "measurements"]

REQUIRED_EXPERIMENT_KEYS = ["name", "sample", "date", "responsible"]
REQUIRED_MEASUREMENT_KEYS = ["experiment_id", "value", "unit"]


def load_backup(path, data):
    """Restore experiment data from a backup file with structure validation."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Backup file not found: {path}")

    with open(path, "r", encoding="utf-8") as handle:
        raw = json.load(handle)

    if not isinstance(raw, dict):
        raise ValueError("Backup structure is invalid: expected an object at root")

    if any(key not in raw for key in REQUIRED_KEYS):
        raise ValueError(
            "Backup structure is invalid: missing top-level keys"
            f" (found: {', '.join(raw.keys())})"
        )

    experiments = raw["experiments"]
    measurements = raw["measurements"]

    if not isinstance(experiments, list) or not isinstance(measurements, list):
        raise ValueError(
            "Backup structure is invalid: experiments and measurements must be lists"
        )

    for index, experiment in enumerate(experiments):
        if not isinstance(experiment, dict):
            raise ValueError(
                f"Backup structure is invalid: experiment #{index} is not an object"
            )
        missing = [
            key for key in REQUIRED_EXPERIMENT_KEYS if key not in experiment
        ]
        if missing:
            raise ValueError(
                f"Backup structure is invalid: experiment #{index} is missing "
                f"fields {', '.join(missing)}"
            )

    for index, measurement in enumerate(measurements):
        if not isinstance(measurement, dict):
            raise ValueError(
                f"Backup structure is invalid: measurement #{index} is not an object"
            )
        missing = [
            key for key in REQUIRED_MEASUREMENT_KEYS if key not in measurement
        ]
        if missing:
            raise ValueError(
                f"Backup structure is invalid: measurement #{index} is missing "
                f"fields {', '.join(missing)}"
            )

    return experiments, measurements


def restore_from_backup(path):
    """Load a backup and return a normalized, validated dataset."""
    experiments, measurements = load_backup(path, {})

    normalized = {
        "experiments": [dict(item) for item in experiments],
        "measurements": [dict(item) for item in measurements],
    }

    return normalized


def save_backup(data, path):
    """Write the current dataset to a backup file for later restoration."""
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)

    return True
