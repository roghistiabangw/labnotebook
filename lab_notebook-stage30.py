# === Stage 30: Взвешенный рейтинг ===
# Project: LabNotebook
from typing import Dict, List, Tuple


class ExperimentRating:
    def __init__(self, weights: Dict[str, float]):
        if not weights:
            raise ValueError("weights dictionary must not be empty")
        for name, value in weights.items():
            if value < 0:
                raise ValueError(f"weight for '{name}' must not be negative")
        self.weights: Dict[str, float] = dict(weights)
        self.total_weight: float = sum(self.weights.values())

    @property
    def is_normalized(self) -> bool:
        return abs(self.total_weight - 1.0) < 1e-9

    def set_normalized(self) -> "ExperimentRating":
        if self.total_weight <= 0:
            raise ValueError("total weight must be positive to normalize")
        for name in self.weights:
            self.weights[name] /= self.total_weight
        self.total_weight = 1.0
        return self

    def validate_metrics(self, metrics: Dict[str, float]) -> None:
        for name in self.weights:
            if name not in metrics:
                raise KeyError(f"missing metric '{name}'")
            if metrics[name] is None:
                raise ValueError(f"metric '{name}' must not be None")

    def score(self, metrics: Dict[str, float]) -> Tuple[float, Dict[str, float]]:
        self.validate_metrics(metrics)
        weighted: Dict[str, float] = {}
        raw_sum: float = 0.0
        for name, weight in self.weights.items():
            value = float(metrics[name])
            weighted[name] = value * weight
            raw_sum += weighted[name]
        score: float = raw_sum / self.total_weight
        return score, weighted


def compute_experiment_ranking(
    experiments: List[Dict[str, object]],
    metrics: Dict[str, Dict[str, float]],
    weights: Dict[str, float],
) -> List[Dict[str, object]]:
    rating = ExperimentRating(weights).set_normalized()
    scored: List[Dict[str, object]] = []
    for experiment in experiments:
        experiment_metrics = metrics.get(experiment["id"], {})
        try:
            score, weighted = rating.score(experiment_metrics)
        except (KeyError, ValueError):
            score = 0.0
            weighted = {name: 0.0 for name in weights}
        record = dict(experiment)
        record["rating_score"] = round(score, 4)
        record["rating_detail"] = weighted
        scored.append(record)
    scored.sort(key=lambda record: record["rating_score"], reverse=True)
    return scored


def top_experiments(
    experiments: List[Dict[str, object]],
    metrics: Dict[str, Dict[str, float]],
    weights: Dict[str, float],
    limit: int = 5,
) -> List[Dict[str, object]]:
    ranked = compute_experiment_ranking(experiments, metrics, weights)
    return ranked[:limit]


if __name__ == "__main__":
    demo_metrics: Dict[str, Dict[str, float]] = {
        "exp-001": {"accuracy": 0.95, "speed": 0.80, "safety": 0.90},
        "exp-002": {"accuracy": 0.70, "speed": 0.90, "safety": 0.75},
        "exp-003": {"accuracy": 0.85, "speed": 0.60, "safety": 0.80},
    }
    demo_weights: Dict[str, float] = {"accuracy": 0.5, "speed": 0.3, "safety": 0.2}
    demo_experiments: List[Dict[str, object]] = [
        {"id": "exp-001", "title": "Sample Alpha"},
        {"id": "exp-002", "title": "Sample Beta"},
        {"id": "exp-003", "title": "Sample Gamma"},
    ]
    ranked = compute_experiment_ranking(demo_experiments, demo_metrics, demo_weights)
    for record in ranked:
        print(f"{record['id']} | {record['title']} | score={record['rating_score']}")
    print("weights:", demo_weights)
