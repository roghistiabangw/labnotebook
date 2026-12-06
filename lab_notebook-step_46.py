# === Stage 46: Настройки приложения ===
# Project: LabNotebook
DEFAULTS = {
    "units": "SI",
    "precision": 3,
    "date_format": "%Y-%m-%d",
    "language": "en",
    "temperature_unit": "C",
    "enabled": True,
}

ALLOWED_UNITS = {"SI", "CGS", "Imperial"}
ALLOWED_TEMPERATURE_UNITS = {"C", "F", "K"}
ALLOWED_LANGUAGES = {"en", "ru"}

CONFIG_FILE = "labnotebook.conf"


def validate_unit(value):
    return value if value in ALLOWED_UNITS else DEFAULTS["units"]


def validate_temperature_unit(value):
    return value if value in ALLOWED_TEMPERATURE_UNITS else DEFAULTS["temperature_unit"]


def validate_language(value):
    return value if value in ALLOWED_LANGUAGES else DEFAULTS["language"]


def validate_precision(value):
    try:
        precision = int(value)
    except (TypeError, ValueError):
        return DEFAULTS["precision"]
    return precision if 0 <= precision <= 15 else DEFAULTS["precision"]


def validate_config(raw):
    result = dict(DEFAULTS)
    if raw:
        if "units" in raw:
            result["units"] = validate_unit(raw["units"])
        if "precision" in raw:
            result["precision"] = validate_precision(raw["precision"])
        if "date_format" in raw:
            result["date_format"] = raw["date_format"]
        if "language" in raw:
            result["language"] = validate_language(raw["language"])
        if "temperature_unit" in raw:
            result["temperature_unit"] = validate_temperature_unit(raw["temperature_unit"])
        if "enabled" in raw:
            result["enabled"] = bool(raw["enabled"])
    return result


def load_config(path=CONFIG_FILE):
    result = validate_config(DEFAULTS)
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = eval(compile(handle.read(), path, "eval"), {"__builtins__": {}})
        return validate_config(raw)
    except (OSError, SyntaxError, ValueError):
        return result
