START_MINUTES = 17 * 60 + 52       # 17:52 expressed as minutes since midnight
MINUTES_PER_DAY = 24 * 60

# (question text, minutes to add to the current time to get the correct answer)
PHRASINGS = [
    ("What is the time?", 0),
    ("What time was it 5 minutes ago?", -5),
    ("What time will it be in 10 minutes?", 10),
    ("What time was it one hour ago?", -60),
    ("Repeat the current time.", 0),
]


def format_time(total_minutes: int) -> str:
    """Minutes since midnight -> 'HH:MM', wrapping around at midnight."""
    total_minutes %= MINUTES_PER_DAY
    return f"{total_minutes // 60:02d}:{total_minutes % 60:02d}"


def _phrasing(turn: int, varied: bool):
    return PHRASINGS[turn % len(PHRASINGS)] if varied else PHRASINGS[0]


def build_user_message(turn: int, varied: bool) -> str:
    question, _ = _phrasing(turn, varied)
    return f"Current time: {format_time(START_MINUTES + turn)}. {question}"


def expected_reply(turn: int, varied: bool) -> str:
    _, offset = _phrasing(turn, varied)
    return format_time(START_MINUTES + turn + offset)