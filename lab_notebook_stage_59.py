# === Stage 59: Отмена и повтор ===
# Project: LabNotebook
class OperationStack:
    def __init__(self):
        self._operations = []

    def push(self, operation):
        self._operations.append(operation)

    def pop(self):
        if self._operations:
            return self._operations.pop()
        return None

    def undo_last(self):
        return self.pop()

    def redo_last(self):
        return self.pop()

    def is_empty(self):
        return not self._operations

    def size(self):
        return len(self._operations)


class LabNotebook:
    def __init__(self):
        self._experiments = []
        self._measurements = []
        self._operation_stack = OperationStack()

    def add_experiment(self, name, sample, date, responsible):
        experiment = {
            "name": name,
            "sample": sample,
            "date": date,
            "responsible": responsible,
        }
        self._experiments.append(experiment)
        self._operation_stack.push(("add_experiment", experiment))

    def add_measurement(self, experiment_id, value, unit):
        measurement = {
            "experiment_id": experiment_id,
            "value": value,
            "unit": unit,
        }
        self._measurements.append(measurement)
        self._operation_stack.push(("add_measurement", measurement))

    def undo_last(self):
        operation = self._operation_stack.undo_last()
        if operation is None:
            return None
        action, record = operation
        if action == "add_experiment":
            self._experiments.remove(record)
        elif action == "add_measurement":
            self._measurements.remove(record)
        return record

    def redo_last(self):
        operation = self._operation_stack.redo_last()
        if operation is None:
            return None
        action, record = operation
        if action == "add_experiment":
            self._experiments.append(record)
        elif action == "add_measurement":
            self._measurements.append(record)
        return record

    def get_experiments(self):
        return list(self._experiments)

    def get_measurements(self):
        return list(self._measurements)
