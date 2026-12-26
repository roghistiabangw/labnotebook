# === Stage 80: Демонстрационный сценарий ===
# Project: LabNotebook
def demo():
    experiments = []

    def add_experiment(name, sample, date, responsible):
        exp = {
            "name": name,
            "sample": sample,
            "date": date,
            "responsible": responsible,
            "measurements": [],
        }
        experiments.append(exp)
        return exp

    def add_measurement(exp, label, value, unit, note=""):
        exp["measurements"].append({
            "label": label,
            "value": value,
            "unit": unit,
            "note": note,
        })

    def show_experiment(exp):
        print(f"[Experiment] {exp['name']}")
        print(f"  Sample:      {exp['sample']}")
        print(f"  Date:        {exp['date']}")
        print(f"  Responsible: {exp['responsible']}")
        print("  Measurements:")
        for m in exp["measurements"]:
            print(f"    - {m['label']}: {m['value']} {m['unit']}")
        print()

    add_experiment("pH of water", "distilled", "2024-05-01", "A. Smith")
    add_measurement(
        experiments[0],
        "pH",
        7.02,
        "pH",
        "at 25C",
    )
    add_measurement(
        experiments[0],
        "conductivity",
        0.055,
        "uS/cm",
        "calibrated meter",
    )

    add_experiment("boiling point", "ethanol", "2024-05-02", "B. Jones")
    add_measurement(
        experiments[1],
        "temperature",
        78.3,
        "C",
        "atm 101.3 kPa",
    )

    show_experiment(experiments[0])
    show_experiment(experiments[1])
    print("Demo complete.")
