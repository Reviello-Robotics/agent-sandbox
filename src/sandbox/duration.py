import re


class DurationError(ValueError):
    """Raised when a duration string is invalid."""


def parse_duration(text: str) -> int:
    """Convert a duration string to whole seconds.

    Format: one or more <integer><unit> groups, no spaces, units in this
    order without repeats: h, m, s. Each unit is optional, but at least one
    group is required. Examples: "1h30m" -> 5400, "45s" -> 45, "2h5s" -> 7205.

    Raises DurationError for an empty string, unknown units, out-of-order or
    repeated units, missing numbers, or any other characters.
    """
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?", text)
    if match is None or all(value is None for value in match.groups()):
        raise DurationError("invalid duration")

    hours, minutes, seconds = (int(value or 0) for value in match.groups())
    return hours * 3600 + minutes * 60 + seconds
