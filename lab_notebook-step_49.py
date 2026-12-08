# === Stage 49: Буфер журнала ===
# Project: LabNotebook
MAX_MESSAGES = 50


class MessageBuffer:
    def __init__(self, limit):
        self._limit = max(1, int(limit))
        self._messages = []

    def add(self, message):
        self._messages.append(message)
        while len(self._messages) > self._limit:
            self._messages.pop(0)

    def last(self):
        return self._messages[-1] if self._messages else None

    def __len__(self):
        return len(self._messages)
