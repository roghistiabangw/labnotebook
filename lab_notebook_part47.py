# === Stage 47: Настройки из окружения ===
# Project: LabNotebook
import os
from typing import Any, Dict, Optional


PROJECT_PREFIX = "LABNOTEBOOK"


def _join_prefix(key: str) -> str:
    return f"{PROJECT_PREFIX}_{key.upper()}"


def load_settings(env: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
    """Load project settings from environment variables with the project prefix.

    Missing variables are skipped; each loaded value is stored under its
    original (lower-cased) key so callers can look them up predictably.
    """
    if env is None:
        env = os.environ
    settings: Dict[str, Any] = {}
    for raw_key, raw_value in env.items():
        if not raw_key.startswith(_join_prefix("")):
            continue
        setting_key = raw_key[len(_join_prefix("")):]
        settings[setting_key] = _coerce(raw_value)
    return settings


def _coerce(raw_value: str) -> Any:
    try:
        return int(raw_value)
    except ValueError:
        pass
    try:
        return float(raw_value)
    except ValueError:
        pass
    stripped = raw_value.strip()
    if stripped.lower() in {"true", "false"}:
        return stripped.lower() == "true"
    return stripped
