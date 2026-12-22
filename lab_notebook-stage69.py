# === Stage 69: Тесты импорта и экспорта ===
# Project: LabNotebook
import json
import csv
import io
from typing import List, Dict, Any, Union


def _serialize_experiment(exp: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "name": exp.get("name"),
        "sample": exp.get("sample"),
        "date": exp.get("date"),
        "owner": exp.get("owner"),
    }


def export_to_json(experiments: List[Dict[str, Any]], measurements: List[Dict[str, Any]]) -> str:
    payload = {
        "experiments": [_serialize_experiment(e) for e in experiments],
        "measurements": measurements,
    }
    encoded = json.dumps(payload, indent=2, ensure_ascii=False)
    return encoded


def export_to_csv(experiments: List[Dict[str, Any]]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["name", "sample", "date", "owner"])
    for exp in experiments:
        writer.writerow([exp.get("name"), exp.get("sample"), exp.get("date"), exp.get("owner")])
    return output.getvalue()


def import_from_json(text: str) -> Dict[str, Any]:
    decoded = json.loads(text)
    return {
        "experiments": decoded.get("experiments", []),
        "measurements": decoded.get("measurements", []),
    }


def import_from_csv(text: str) -> List[Dict[str, Any]]:
    records: List[Dict[str, Any]] = []
    reader = csv.DictReader(io.StringIO(text))
    for row in reader:
        records.append({
            "name": row.get("name"),
            "sample": row.get("sample"),
            "date": row.get("date"),
            "owner": row.get("owner"),
        })
    return records


def roundtrip_json(experiments: List[Dict[str, Any]], measurements: List[Dict[str, Any]]) -> None:
    exported = export_to_json(experiments, measurements)
    imported = import_from_json(exported)
    assert imported["experiments"] == experiments
    assert imported["measurements"] == measurements


def roundtrip_csv(experiments: List[Dict[str, Any]]) -> None:
    exported = export_to_csv(experiments)
    imported = import_from_csv(exported)
    assert imported == experiments
