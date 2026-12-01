from sandbox.duration import DurationError


def format_duration(seconds: int) -> str:
    """Convert whole seconds to a duration string accepted by parse_duration.

    Units are emitted in the order h, m, s; zero-valued units are omitted,
    except that 0 is formatted as "0s". Examples: 5400 -> "1h30m",
    45 -> "45s", 7205 -> "2h5s", 3661 -> "1h1m1s".

    Raises DurationError if seconds is not an int (bool is rejected) or is negative.
    """
    if isinstance(seconds, bool) or not isinstance(seconds, int) or seconds < 0:
        raise DurationError("seconds must be a non-negative int")
    
    if seconds == 0:
        return "0s"
    
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    
    parts = []
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs:
        parts.append(f"{secs}s")
    
    return "".join(parts)