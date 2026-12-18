# === Stage 68: Тесты граничных случаев ===
# Project: LabNotebook
from datetime import datetime, date

def parse_date(value):
    if value is None or value.strip() == "":
        raise ValueError("Date must not be empty")
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(value.strip(), fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unrecognized date format: {value!r}")


def clamp_length(text, max_len=1024):
    if not text or text.strip() == "":
        return ""
    if len(text) > max_len:
        return text[:max_len]
    return text


def validate_experiment(name, sample, date_str, owner):
    if name is None or not name.strip():
        raise ValueError("Experiment name must not be empty")
    if sample is None or not sample.strip():
        raise ValueError("Sample must not be empty")
    if owner is None or not owner.strip():
        raise ValueError("Owner must not be empty")
    parsed = parse_date(date_str)
    if parsed > date.today():
        raise ValueError("Date cannot be in the future")
    return {
        "name": clamp_length(name),
        "sample": clamp_length(sample),
        "date": parsed.isoformat(),
        "owner": clamp_length(owner),
    }


def validate_measurement(experiment, value, unit, note=""):
    if experiment is None or not experiment.get("name"):
        raise ValueError("Measurement requires a valid experiment")
    if value is None or (isinstance(value, (int, float)) and not value):
        raise ValueError("Measurement value must not be empty")
    if value != value:
        raise ValueError("Measurement value must not be NaN")
    if unit is None or not unit.strip():
        raise ValueError("Measurement unit must not be empty")
    return {
        "experiment": experiment["name"],
        "value": value,
        "unit": clamp_length(unit),
        "note": clamp_length(note),
    }


def build_experiment(name, sample, date_str, owner):
    return validate_experiment(name, sample, date_str, owner)


def build_measurement(experiment, value, unit, note=""):
    return validate_measurement(experiment, value, unit, note)


if __name__ == "__main__":
    exp = build_experiment("Titration", "NaOH", "2024-01-15", "Alice")
    print(exp)
    meas = build_measurement(exp, 24.5, "mL", "endpoint")
    print(meas)
