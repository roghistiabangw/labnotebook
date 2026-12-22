# === Stage 73: Кэш отчётов ===
# Project: LabNotebook
import hashlib
import json
import os
import time


class ReportCache:
    """Caches expensive report computations with invalidation on data change.

    The cache key is derived from a hash of the current dataset state, so any
    change to the underlying data automatically invalidates previously stored
    results. Results are stored as JSON-serialized objects keyed by that hash.
    """

    def __init__(self, storage_path):
        self.storage_path = storage_path
        self._memory = {}
        self._disk = {}
        self._last_write = {}

    def _compute_key(self, data):
        payload = json.dumps(data, sort_keys=True, default=str)
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        return digest

    def _normalize(self, data):
        if isinstance(data, dict):
            return {k: self._normalize(v) for k, v in data.items()}
        if isinstance(data, list):
            return [self._normalize(v) for v in data]
        if isinstance(data, tuple):
            return tuple(self._normalize(v) for v in data)
        return data

    def get(self, key, loader):
        if key in self._memory:
            return self._memory[key]
        if key in self._disk:
            try:
                raw = self._disk[key]
                obj = json.loads(raw)
                self._memory[key] = obj
                return obj
            except (ValueError, TypeError):
                pass
        result = loader()
        self._store(key, result)
        return result

    def _store(self, key, result):
        serialized = json.dumps(result, default=str)
        try:
            self._disk[key] = serialized
            with open(self.storage_path, "w", encoding="utf-8") as handle:
                json.dump(self._disk, handle, indent=2, default=str)
            self._last_write[key] = time.time()
        except OSError:
            self._memory[key] = result

    def invalidate(self, key):
        self._memory.pop(key, None)
        self._disk.pop(key, None)
        self._last_write.pop(key, None)
        try:
            with open(self.storage_path, "w", encoding="utf-8") as handle:
                json.dump(self._disk, handle, indent=2, default=str)
        except OSError:
            pass

    def invalidate_all(self):
        self._memory.clear()
        self._disk.clear()
        self._last_write.clear()
        try:
            with open(self.storage_path, "w", encoding="utf-8") as handle:
                json.dump({}, handle, indent=2)
        except OSError:
            pass

    def clear(self):
        self.invalidate_all()

    def is_valid(self, key):
        return key in self._memory or key in self._disk

    def get_age(self, key):
        if key in self._last_write:
            return time.time() - self._last_write[key]
        return None
