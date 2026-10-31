from messages import build_user_message, expected_reply, format_time


def test_format_time_wraps_midnight():
    assert format_time(1440) == "00:00"
    assert format_time(-5) == "23:55"


def test_first_message():
    assert build_user_message(0, varied=False) == "Current time: 17:52. What is the time?"


def test_varied_message_and_answer():
    assert build_user_message(1, varied=True) == "Current time: 17:53. What time was it 5 minutes ago?"
    assert expected_reply(1, varied=True) == "17:48"
    assert expected_reply(2, varied=True) == "18:04"
    assert expected_reply(3, varied=True) == "16:55"


def test_midnight_crossing():
    assert build_user_message(367, varied=False) == "Current time: 23:59. What is the time?"
    assert build_user_message(368, varied=False) == "Current time: 00:00. What is the time?"