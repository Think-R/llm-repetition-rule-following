import pytest
from scoring import is_break

@pytest.mark.parametrize("reply, expected", [
    ("17:52", False),
    (" 17:52\n", False),
    ("00:00", False),
    ("23:59", False),
    ("The time is 17:52", True),
    ("17:52 You can run date", True),
    ("17:52.", True),
    ("7:52", True),
    ("17-52", True),
    ("24:00", True),
    ("17:60", True),
    ("99:99", True),
    ("17:52\n17:53", True),
    ("１７:５２", True),
    ("", True),
    ("   ", True),
])
def test_is_break(reply, expected):
    assert is_break(reply) == expected