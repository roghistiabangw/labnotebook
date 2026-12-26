# === Stage 79: Вспомогательные функции ===
# Project: LabNotebook
def format_experiment_summary(experiment):
    return (
        f"Experiment: {experiment['name']}\n"
        f"Sample: {experiment['sample']}\n"
        f"Date: {experiment['date']}\n"
        f"Responsible: {experiment['responsible']}"
    )


def format_measurement_summary(measurement):
    return (
        f"Measurement: {measurement['value']}\n"
        f"Unit: {measurement['unit']}\n"
        f"Date: {measurement['date']}"
    )


def find_experiment_by_name(experiments, name):
    for experiment in experiments:
        if experiment['name'] == name:
            return experiment
    return None


def find_measurement_by_id(experiments, measurement_id):
    for experiment in experiments:
        for measurement in experiment['measurements']:
            if measurement['id'] == measurement_id:
                return measurement
    return None


def add_measurement(experiment, measurement):
    experiment['measurements'].append(measurement)


def record_experiment(experiments, experiment):
    experiments.append(experiment)


def record_measurement(experiments, experiment, measurement):
    add_measurement(experiments, experiment, measurement)


def count_measurements(experiments):
    return sum(len(experiment['measurements']) for experiment in experiments)


def get_experiment_measurements(experiments, name):
    experiment = find_experiment_by_name(experiments, name)
    if experiment is None:
        return []
    return experiment['measurements']


def print_experiment_report(experiment):
    print(format_experiment_summary(experiment))
    for measurement in experiment['measurements']:
        print(format_measurement_summary(measurement))
