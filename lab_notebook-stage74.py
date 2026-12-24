# === Stage 74: Индексы по полям ===
# Project: LabNotebook
import bisect
import threading


class LabNotebookIndex:
    def __init__(self):
        self._name_index = []
        self._sample_index = []
        self._lock = threading.RLock()

    def add(self, experiment):
        name = experiment.get("name", "")
        sample = experiment.get("sample", "")
        with self._lock:
            pos_name = bisect.bisect_right(self._name_index, name)
            self._name_index[pos_name:pos_name] = [experiment]

            pos_sample = bisect.bisect_right(self._sample_index, sample)
            self._sample_index[pos_sample:pos_sample] = [experiment]

    def remove(self, experiment):
        name = experiment.get("name", "")
        sample = experiment.get("sample", "")
        with self._lock:
            self._remove_one(self._name_index, experiment)
            self._remove_one(self._sample_index, experiment)

    @staticmethod
    def _remove_one(index, experiment):
        target = id(experiment)
        for pos, item in enumerate(index):
            if id(item) == target:
                del index[pos]
                return

    def find_by_name(self, name):
        with self._lock:
            return [item for item in self._name_index if item.get("name", "") == name]

    def find_by_sample(self, sample):
        with self._lock:
            return [item for item in self._sample_index if item.get("sample", "") == sample]
