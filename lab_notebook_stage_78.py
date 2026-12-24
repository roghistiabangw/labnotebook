# === Stage 78: События приложения ===
# Project: LabNotebook
from collections import defaultdict


class ExperimentEvent:
    """Describes an event that happened to an experiment record."""

    def __init__(self, experiment_id, change):
        self.experiment_id = experiment_id
        self.change = change


class EventDispatcher:
    """Routes experiment events to the handlers that care about them."""

    def __init__(self):
        self._handlers = defaultdict(list)

    def subscribe(self, event_type, handler):
        self._handlers[event_type].append(handler)

    def unsubscribe(self, event_type, handler):
        handlers = self._handlers.get(event_type, [])
        if handler in handlers:
            handlers.remove(handler)

    def dispatch(self, event_type, event):
        for handler in list(self._handlers.get(event_type, [])):
            handler(event)


def build_sample_events():
    dispatcher = EventDispatcher()

    def log_changes(event):
        print(f"[log] experiment {event.experiment_id}: {event.change}")

    def notify_owner(event):
        print(f"[notify] experiment {event.experiment_id}: {event.change}")

    dispatcher.subscribe("update", log_changes)
    dispatcher.subscribe("update", notify_owner)

    dispatcher.dispatch("update", ExperimentEvent("EXP-001", "sample added"))
    return dispatcher
