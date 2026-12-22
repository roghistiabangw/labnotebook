# === Stage 72: Замеры производительности ===
# Project: LabNotebook
import time

from labnotebook.experiments import Experiment, Measurement


def build_demo_records(count):
    records = []
    for index in range(count):
        experiment = Experiment(
            title=f"Experiment {index}",
            sample=f"Sample {index}",
            date=f"2024-01-0{index % 9 + 1}",
            owner=f"User {index % 5}",
        )
        measurement = Measurement(
            name=f"Measurement {index}",
            value=float(index),
            unit="units",
        )
        experiment.measurements.append(measurement)
        records.append(experiment)
    return records


def time_operation(operation, records):
    start = time.perf_counter()
    operation(records)
    elapsed = time.perf_counter() - start
    return elapsed


def main():
    records = build_demo_records(1000)
    print(f"Built {len(records)} demonstration records")

    time_to_add_experiment = time_operation(
        lambda records: [Experiment(title="Exp", sample="S", date="2024-01-01", owner="User").measurements.append(Measurement(name="M", value=1.0, unit="u")) for _ in records],
        records,
    )
    print(f"Adding experiment to records: {time_to_add_experiment:.6f} seconds")

    time_to_add_measurement = time_operation(
        lambda records: [r.measurements.append(Measurement(name="M", value=float(i), unit="u")) for i, r in enumerate(records)],
        records,
    )
    print(f"Adding measurement to records: {time_to_add_measurement:.6f} seconds")

    time_to_count = time_operation(lambda records: sum(len(r.measurements) for r in records), records)
    print(f"Counting measurements: {time_to_count:.6f} seconds")


if __name__ == "__main__":
    main()
