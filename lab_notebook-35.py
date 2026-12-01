# === Stage 35: Экспорт в JSON ===
# Project: LabNotebook
import json


def experiment_to_dict(experiment):
    return {
        "name": experiment["name"],
        "sample": experiment["sample"],
        "date": experiment["date"],
        "responsible": experiment["responsible"],
    }


def measurement_to_dict(measurement):
    return {
        "experiment": measurement["experiment"],
        "value": measurement["value"],
        "unit": measurement["unit"],
        "precision": measurement.get("precision", 3),
    }


def export_experiment(experiment, indent=2):
    return json.dumps(
        {"experiment": experiment_to_dict(experiment)},
        indent=indent,
        sort_keys=True,
        ensure_ascii=False,
    )


def export_measurement(measurement, indent=2):
    return json.dumps(
        {"measurement": measurement_to_dict(measurement)},
        indent=indent,
        sort_keys=True,
        ensure_ascii=False,
    )


def export_experiment_measurements(experiment, measurements, indent=2):
    return json.dumps(
        {
            "experiment": experiment_to_dict(experiment),
            "measurements": [
                measurement_to_dict(m) for m in measurements
            ],
        },
        indent=indent,
        sort_keys=True,
        ensure_ascii=False,
    )


def export_journal(journal, indent=2):
    return json.dumps(
        {
            "experiments": [
                experiment_to_dict(e) for e in journal["experiments"]
            ],
            "measurements": [
                measurement_to_dict(m) for m in journal["measurements"]
            ],
        },
        indent=indent,
        sort_keys=True,
        ensure_ascii=False,
    )


def export_conclusion(conclusion, indent=2):
    return json.dumps(
        {
            "title": conclusion["title"],
            "observations": conclusion.get("observations", []),
            "result": conclusion.get("result"),
        },
        indent=indent,
        sort_keys=True,
        ensure_ascii=False,
    )


def export_record(record, indent=2):
    return json.dumps(
        {
            "experiment": experiment_to_dict(record["experiment"]),
            "measurements": [
                measurement_to_dict(m) for m in record["measurements"]
            ],
            "conclusion": export_conclusion(record["conclusion"], indent),
        },
        indent=indent,
        sort_keys=True,
        ensure_ascii=False,
    )
