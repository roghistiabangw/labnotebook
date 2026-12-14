# === Stage 60: Шаблоны записей ===
# Project: LabNotebook
import datetime


class ExperimentTemplate:
    """Base template for a laboratory experiment."""

    def __init__(self, name, sample, date, responsible):
        self.name = name
        self.sample = sample
        self.date = date
        self.responsible = responsible

    def create(self):
        return self

    def __repr__(self):
        return (
            f"ExperimentTemplate(name={self.name!r}, "
            f"sample={self.sample!r}, "
            f"date={self.date!r}, responsible={self.responsible!r})"
        )


class Experiment:
    """Concrete experiment created from a template."""

    def __init__(self, name, sample, date, responsible):
        self.name = name
        self.sample = sample
        self.date = date
        self.responsible = responsible

    def add_measurement(self, measurement):
        measurement.experiment = self
        self.measurements.append(measurement)

    def __repr__(self):
        return (
            f"Experiment(name={self.name!r}, "
            f"sample={self.sample!r}, "
            f"date={self.date!r}, responsible={self.responsible!r})"
        )


def make_experiment(name, sample, date, responsible):
    template = ExperimentTemplate(name, sample, date, responsible)
    experiment = Experiment(
        template.name,
        template.sample,
        template.date,
        template.responsible,
    )
    return experiment


def apply_template(template, **overrides):
    experiment = Experiment(
        template.name,
        template.sample,
        template.date,
        template.responsible,
    )
    for field, value in overrides.items():
        setattr(experiment, field, value)
    return experiment


if __name__ == "__main__":
    base = ExperimentTemplate(
        name="Dilution Test",
        sample="NaCl solution",
        date=datetime.date(2024, 1, 15),
        responsible="Dr. Smith",
    )

    first = apply_template(base, name="Dilution Test A")
    second = make_experiment(
        name="Dilution Test B",
        sample="KCl solution",
        date=datetime.date(2024, 1, 16),
        responsible="Dr. Jones",
    )

    print(first)
    print(second)
