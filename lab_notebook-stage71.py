# === Stage 71: Проверка целостности ===
# Project: LabNotebook
import datetime


def check_integrity(notebook):
    errors = []
    for experiment in notebook.experiments:
        if not experiment.name:
            errors.append("Experiment has no name")
        if not experiment.sample:
            errors.append("Experiment has no sample")
        if not experiment.responsible:
            errors.append("Experiment has no responsible person")
        if experiment.date is None:
            errors.append("Experiment has no date")
        for measurement in experiment.measurements:
            if not isinstance(measurement.value, (int, float)):
                errors.append("Measurement value is not numeric")
            if measurement.unit is None:
                errors.append("Measurement has no unit")
    return errors


def fix_simple_problems(notebook):
    for experiment in notebook.experiments:
        if not experiment.name:
            experiment.name = "Untitled Experiment"
        if not experiment.sample:
            experiment.sample = "Unknown"
        if not experiment.responsible:
            experiment.responsible = "Unassigned"
        if experiment.date is None:
            experiment.date = datetime.date.today()
        for measurement in experiment.measurements:
            if not isinstance(measurement.value, (int, float)):
                measurement.value = 0.0
            if measurement.unit is None:
                measurement.unit = "unit"
    return errors


def validate_date(value):
    if value is None:
        return False
    if isinstance(value, datetime.datetime):
        return True
    if isinstance(value, datetime.date):
        return True
    try:
        datetime.datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def normalize_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        try:
            return datetime.datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            return None
    return None


def check_measurement_bounds(measurement, low=None, high=None):
    if not isinstance(measurement.value, (int, float)):
        return False
    if low is not None and measurement.value < low:
        return False
    if high is not None and measurement.value > high:
        return False
    return True


def fix_measurement_bounds(measurement, low=None, high=None):
    if not isinstance(measurement.value, (int, float)):
        measurement.value = 0.0
    if low is not None and measurement.value < low:
        measurement.value = low
    if high is not None and measurement.value > high:
        measurement.value = high
    return measurement
