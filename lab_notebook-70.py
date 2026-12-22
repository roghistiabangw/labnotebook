# === Stage 70: Проверки на случайных данных ===
# Project: LabNotebook
import random

random.seed(42)

sample_names = [
    "distilled water", "sodium chloride", "copper sulfate",
    "ethanol", "glucose solution", "hydrochloric acid",
]

experiment_titles = [
    "pH measurement", "conductivity test", "boiling point",
    "density determination", "viscosity check", "refractive index",
]

responsible_roles = [
    "assistant", "lead researcher", "intern", "senior analyst",
]

# Experiment property checks on randomly generated data.
generated_experiments = []
for _ in range(20):
    title = random.choice(experiment_titles)
    sample = random.choice(sample_names)
    day = random.randint(1, 28)
    month = random.randint(1, 12)
    year = random.randint(2019, 2024)
    responsible = random.choice(responsible_roles)

    date = (year, month, day)

    valid = (
        isinstance(title, str) and len(title) > 0
    ) and (
        isinstance(sample, str) and len(sample) > 0
    ) and (
        isinstance(date, tuple) and len(date) == 3
    ) and (
        isinstance(responsible, str) and len(responsible) > 0
    )

    generated_experiments.append({
        "title": title,
        "sample": sample,
        "date": date,
        "responsible": responsible,
        "valid": valid,
    })

valid_count = sum(1 for exp in generated_experiments if exp["valid"])
print(f"checked experiments: {len(generated_experiments)}")
print(f"valid experiments: {valid_count}")

# Measurement property checks on randomly generated data.
generated_measurements = []
for _ in range(20):
    value = random.uniform(-10.0, 100.0)
    unit = random.choice(["C", "g/L", "mS/cm", "Pa.s", "dimensionless"])

    valid = (
        isinstance(value, (int, float)) and not isinstance(value, bool)
    ) and value == value and value != float("inf") and value != float("-inf")

    generated_measurements.append({
        "value": value,
        "unit": unit,
        "valid": valid,
    })

valid_measurements = sum(1 for m in generated_measurements if m["valid"])
print(f"checked measurements: {len(generated_measurements)}")
print(f"valid measurements: {valid_measurements}")
