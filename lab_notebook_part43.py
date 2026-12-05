# === Stage 43: Табличный вывод ===
# Project: LabNotebook
def format_table(headers, rows, widths=None):
    headers = list(headers)
    rows = [list(row) for row in rows]
    if widths is None:
        widths = [max(len(str(headers[i])), *map(len, [str(r[i]) for r in rows])) for i in range(len(headers))]
    fmt = "{:<" + str(widths[0]) + "}  {:<" + str(widths[1]) + "}  {:<" + str(widths[2]) + "}"
    lines = [fmt.format(*headers)]
    lines.append("-" * widths[0] + "-" + "-" * widths[1] + "-" + "-" * widths[2])
    for row in rows:
        cells = row[:len(headers)]
        if len(cells) < len(headers):
            cells = cells + [""] * (len(headers) - len(cells))
        elif len(cells) > len(headers):
            cells = cells[:len(headers)]
        lines.append(fmt.format(*cells))
    return "\n".join(lines)


def truncate(value, limit):
    text = str(value)
    if len(text) <= limit:
        return text
    if limit <= 0:
        return ""
    if limit == 1:
        return " "
    return text[:limit - 3] + "\u2026"


def render_experiment_table(experiments, columns=("name", "sample", "date", "owner"), max_width=40):
    headers = columns
    rows = []
    for exp in experiments:
        row = []
        for col in columns:
            row.append(truncate(exp.get(col, ""), max_width))
        rows.append(row)
    return format_table(headers, rows)
