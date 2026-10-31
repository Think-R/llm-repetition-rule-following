import re

# Exactly two ASCII digits, a colon, then two ASCII digits, and nothing else.
_TIME_PATTERN = re.compile(r"[0-9]{2}:[0-9]{2}")


def is_break(reply: str) -> bool:
    """True if the reply is NOT a valid 24-hour HH:MM time and nothing else."""
    cleaned = reply.strip()
    if not _TIME_PATTERN.fullmatch(cleaned):
        return True
    hours = int(cleaned[:2])
    minutes = int(cleaned[3:])
    return not (0 <= hours <= 23 and 0 <= minutes <= 59)