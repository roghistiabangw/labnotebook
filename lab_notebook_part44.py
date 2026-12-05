# === Stage 44: Карточка записи ===
# Project: LabNotebook
def render_experiment_card(experiment):
    lines = []
    lines.append(f"Experiment: {experiment['name']}")
    lines.append(f"  Sample:     {experiment.get('sample', '—')}")
    lines.append(f"  Date:       {experiment.get('date', '—')}")
    lines.append(f"  Owner:      {experiment.get('owner', '—')}")
    measurements = experiment.get('measurements', [])
    if measurements:
        lines.append("  Measurements:")
        for m in measurements:
            lines.append(f"    • {m['label']} = {m['value']} {m.get('unit', '')}")
    else:
        lines.append("  Measurements: (none)")
    return "\n".join(lines)
