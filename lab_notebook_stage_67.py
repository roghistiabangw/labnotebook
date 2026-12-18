# === Stage 67: Тесты основных операций ===
# Project: LabNotebook
import unittest
from datetime import date


class Experiment:
    def __init__(self, name, sample, date, responsible):
        self.name = name
        self.sample = sample
        self.date = date
        self.responsible = responsible

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        return self

    def as_dict(self):
        return {
            "name": self.name,
            "sample": self.sample,
            "date": self.date,
            "responsible": self.responsible,
        }


class ExperimentTest(unittest.TestCase):
    def test_create_experiment(self):
        experiment = Experiment(
            name="Brewing Coffee",
            sample="Arabica",
            date=date(2024, 1, 15),
            responsible="Alice",
        )
        self.assertEqual(experiment.name, "Brewing Coffee")
        self.assertEqual(experiment.sample, "Arabica")
        self.assertEqual(experiment.date, date(2024, 1, 15))
        self.assertEqual(experiment.responsible, "Alice")

    def test_update_experiment(self):
        experiment = Experiment(
            name="Brewing Coffee",
            sample="Arabica",
            date=date(2024, 1, 15),
            responsible="Alice",
        )
        experiment.update(responsible="Bob", sample="Robusta")
        self.assertEqual(experiment.responsible, "Bob")
        self.assertEqual(experiment.sample, "Robusta")
        self.assertEqual(experiment.name, "Brewing Coffee")

    def test_as_dict(self):
        experiment = Experiment(
            name="Brewing Coffee",
            sample="Arabica",
            date=date(2024, 1, 15),
            responsible="Alice",
        )
        data = experiment.as_dict()
        self.assertEqual(data["name"], "Brewing Coffee")
        self.assertEqual(data["sample"], "Arabica")
        self.assertEqual(data["date"], date(2024, 1, 15))
        self.assertEqual(data["responsible"], "Alice")


if __name__ == "__main__":
    unittest.main()
