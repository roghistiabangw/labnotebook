# === Stage 55: Режим dry-run ===
# Project: LabNotebook
def render_dry_run_report(before: dict, after: dict) -> str:
    lines = []
    lines.append("DRY-RUN: no changes will be persisted")
    lines.append("Experiment id: {}".format(before.get("id")))
    lines.append("Experiment name: {}".format(before.get("name")))
    lines.append("")
    lines.append("The following fields would be modified:")
    for key in sorted(set(before) | set(after)):
        old_value = before.get(key, "<absent>")
        new_value = after.get(key, "<absent>")
        if old_value == new_value:
            continue
        lines.append("  - {}: {!r} -> {!r}".format(key, old_value, new_value))
    if not lines[3:]:
        lines.append("  (no fields would change)")
    lines.append("")
    lines.append("Apply with --commit to persist these changes.")
    return "\n".join(lines)


def apply_experiment_update(experiments: dict, experiment_id: str,
                            changes: dict, dry_run: bool = False) -> dict:
    before = dict(experiments.get(experiment_id, {}))
    after = dict(before)
    after.update(changes)
    if dry_run:
        print(render_dry_run_report(before, after))
        return dict(before)
    experiments[experiment_id] = after
    return after


def apply_measurement_addition(measurements: dict, experiment_id: str,
                               measurement: dict, dry_run: bool = False) -> dict:
    before = dict(measurements.get(experiment_id, {}))
    after = dict(before)
    after.setdefault("measurements", [])
    after["measurements"].append(measurement)
    if dry_run:
        print(render_dry_run_report(before, after))
        return dict(before)
    measurements.setdefault(experiment_id, after)
    return after


def apply_experiment_deletion(experiments: dict, experiment_id: str,
                              dry_run: bool = False) -> bool:
    if experiment_id not in experiments:
        return False
    before = dict(experiments.pop(experiment_id))
    if dry_run:
        print("DRY-RUN: experiment '{}' would be removed".format(experiment_id))
        print("DRY-RUN: {}".format(render_dry_run_report(before, {})))
        return True
    return True
