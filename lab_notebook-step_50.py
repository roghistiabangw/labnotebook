# === Stage 50: Разбор чисел и дат ===
# Project: LabNotebook
class ParseError(Exception):
    """Raised when a value cannot be parsed from its string representation."""


def parse_number(raw):
    """Parse a numeric value from a string.

    Accepts integers, decimals, and scientific notation. Returns a float
    or an int, depending on whether the value has a fractional part.

    Raises ParseError with a human-readable message on failure.
    """
    if raw is None:
        raise ParseError("empty value: no number provided")
    text = str(raw).strip()
    if not text:
        raise ParseError("empty value: blank string")
    try:
        value = float(text)
    except (TypeError, ValueError):
        raise ParseError("not a number: '%s'" % text)
    if value.is_integer():
        return int(value)
    return value


def parse_date(raw):
    """Parse a date value from a string.

    Accepts ISO 8601 dates (YYYY-MM-DD) as well as a handful of common
    human-readable formats. Returns a datetime.date object.

    Raises ParseError with a human-readable message on failure.
    """
    if raw is None:
        raise ParseError("empty value: no date provided")
    text = str(raw).strip()
    if not text:
        raise ParseError("empty value: blank string")
    formats = (
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d.%m.%Y",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%B %d, %Y",
        "%b %d, %Y",
        "%d %B %Y",
        "%d %b %Y",
    )
    for fmt in formats:
        try:
            return datetime.date(*datetime.datetime.strptime(text, fmt).tm_year,
                                 datetime.datetime.strptime(text, fmt).tm_mon,
                                 datetime.datetime.strptime(text, fmt).tm_mday)
        except (ValueError, TypeError):
            continue
    raise ParseError("unrecognized date format: '%s'" % text)
