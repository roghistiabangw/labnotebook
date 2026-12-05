# === Stage 42: Отчёт в Markdown ===
# Project: LabNotebook
def render_markdown_report(experiments):
    """Render a lab notebook report as a Markdown table."""
    lines = ["# Lab Notebook Report", ""]
    for exp in experiments:
        samples = []
        for measurement in exp.get("measurements", []):
            samples.append(f"{measurement['name']} = {measurement['value']}{measurement['unit']}")
        samples_str = ", ".join(samples) if samples else "—"
        lines.append(f"## {exp['name']}")
        lines.append("")
        lines.append(f"| Field | Value |")
        lines.append(f"|-------|-------|")
        lines.append(f"| Sample | {exp['sample']} |")
        lines.append(f"| Date | {exp['date']} |")
        lines.append(f"| Responsible | {exp['responsible']} |")
        lines.append(f"| Measurements | {samples_str} |")
        lines.append("")
    return "\n".join(lines)
