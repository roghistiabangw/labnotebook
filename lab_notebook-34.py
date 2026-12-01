# === Stage 34: Сериализация ===
# Project: LabNotebook
FORMAT_VERSION = 1


def serialize_experiment_to_dict(experiment):
    return {
        "version": FORMAT_VERSION,
        "type": "experiment",
        "name": experiment.get("name"),
        "sample": experiment.get("sample"),
        "date": experiment.get("date"),
        "responsible": experiment.get("responsible"),
    }


def serialize_measurement_to_dict(measurement, experiment):
    return {
        "version": FORMAT_VERSION,
        "type": "measurement",
        "experiment": experiment.get("id"),
        "value": measurement.get("value"),
        "unit": measurement.get("unit"),
        "timestamp": measurement.get("timestamp"),
    }


def validate_experiment_dict(data):
    if not isinstance(data, dict):
        raise ValueError("Experiment data must be a dictionary")
    if data.get("version") != FORMAT_VERSION:
        raise ValueError("Unsupported experiment format version")
    if not data.get("name"):
        raise ValueError("Experiment name is required")
    if not data.get("sample"):
        raise ValueError("Experiment sample is required")
    if not data.get("responsible"):
        raise ValueError("Experiment responsible is required")
    return data


def validate_measurement_dict(data, experiments):
    if not isinstance(data, dict):
        raise ValueError("Measurement data must be a dictionary")
    if data.get("version") != FORMAT_VERSION:
        raise ValueError("Unsupported measurement format version")
    if not data.get("value"):
        raise ValueError("Measurement value is required")
    experiment_id = data.get("experiment")
    if experiment_id not in experiments:
        raise ValueError("Measurement references unknown experiment")
    return data
