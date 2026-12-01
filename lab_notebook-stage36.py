# === Stage 36: Экспорт в CSV ===
# Project: LabNotebook
import csv
from io import StringIO


def export_experiment_to_csv_string(experiment):
    buffer = StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_MINIMAL, escapechar='\\', lineterminator='\n')
    writer.writerow(['name', 'sample', 'date', 'owner'])
    for measurement in experiment.measurements:
        writer.writerow([
            experiment.name,
            _csv_escape(measurement.sample),
            measurement.date,
            experiment.owner,
            measurement.value,
            measurement.unit,
        ])
    return buffer.getvalue()


def _csv_escape(value):
    if value is None:
        return ''
    return str(value).replace('\\', '\\\\').replace('"', '\\"')
