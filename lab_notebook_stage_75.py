# === Stage 75: Генератор демо-данных ===
# Project: LabNotebook
import random
import datetime
import string

def _random_name(rng):
    first = "".join(rng.choice(string.ascii_lowercase) for _ in range(8))
    last = "".join(rng.choice(string.ascii_uppercase) for _ in range(8))
    return f"{first}-{last}"

def _random_sample(rng):
    prefixes = ("SAMPLE", "STOCK", "BATCH", "ALLOY", "COMPOUND")
    kind = rng.choice(prefixes)
    code = "".join(rng.choice(string.digits + string.ascii_lowercase) for _ in range(6))
    return f"{kind}-{code}"

def _random_measurement(rng):
    return {
        "value": round(rng.uniform(0.01, 1000.0), rng.choice((1, 2, 3))),
        "unit": rng.choice(("g", "mg", "mol", "K", "Pa", "s")),
        "sigma": round(rng.uniform(0.001, 5.0), 4),
        "method": rng.choice(("spectroscopy", "calorimetry", "chromatography", "titration")),
    }

def generate_experiment(rng, idx, start, days_span, responsible_pool):
    date = start + datetime.timedelta(days=rng.randint(0, days_span))
    return {
        "id": f"EXP-{idx:05d}",
        "title": f"Study of {rng.choice(("phase transitions", "reaction kinetics", "diffusion", "thermal stability"))} in {rng.choice(("alloy", "polymer", "composite", "ceramic"))} series",
        "sample": _random_sample(rng),
        "date": date.isoformat(),
        "responsible": rng.choice(responsible_pool),
        "measurements": [_random_measurement(rng) for _ in range(rng.randint(3, 12))],
    }

def generate_dataset(n_experiments, seed, start, days_span, responsible_pool):
    rng = random.Random(seed)
    return [generate_experiment(rng, i, start, days_span, responsible_pool) for i in range(1, n_experiments + 1)]

if __name__ == "__main__":
    pool = ["Dr. Ada", "Dr. Lin", "Dr. Rao", "Dr. Kim", "Dr. Novak"]
    data = generate_dataset(50, seed=20240517, start=datetime.date(2024, 1, 1), days_span=180, responsible_pool=pool)
    print(f"Generated {len(data)} experiments with seed {20240517}")
    print(data[0])
