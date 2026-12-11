# === Stage 52: Выбросы ===
# Project: LabNotebook
def find_outliers(experiments, threshold_std=3.0):
    """
    Find measurements that deviate strongly from the rest in each series.

    A measurement is considered an outlier if its value differs from the
    series mean by more than threshold_std standard deviations.
    """
    outliers = []
    for experiment in experiments:
        samples = experiment["samples"]
        if len(samples) < 2:
            continue
        values = [s["value"] for s in samples]
        mean = sum(values) / len(values)
        variance = sum((v - mean) ** 2 for v in values) / len(values)
        std = variance ** 0.5
        if std == 0:
            continue
        for sample in samples:
            deviation = abs(sample["value"] - mean) / std
            if deviation > threshold_std:
                outliers.append({
                    "experiment": experiment["title"],
                    "sample": sample["name"],
                    "value": sample["value"],
                    "z_score": deviation,
                })
    return outliers
