# === Stage 37: Импорт из CSV ===
# Project: LabNotebook
def parse_csv_experiment_line(header_map, line):
    """Parse a single CSV experiment row, skipping blank lines.

    Args:
        header_map: dict mapping normalized header names to their column index.
        line: the raw CSV line to process.

    Returns:
        A dict with keys 'title', 'sample', 'date', 'responsible' and their
        string values, or None if the line is blank.
    """
    stripped = line.strip()
    if not stripped:
        return None

    record = {}
    for name, index in header_map.items():
        if index >= len(stripped):
            record[name] = ''
            continue
        value = stripped.split(',', index)[index].strip()
        record[name] = value

    if not any(record.values()):
        return None

    return {
        'title': record.get('title', ''),
        'sample': record.get('sample', ''),
        'date': record.get('date', ''),
        'responsible': record.get('responsible', ''),
    }
