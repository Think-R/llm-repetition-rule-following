from analyze import episodes, first_break, transitions


def test_episodes():
    assert episodes([False, True, True, False, True]) == [2, 1]
    assert episodes([True, None, True]) == [1, 1]


def test_first_break():
    assert first_break([False, False, True]) == 2
    assert first_break([False, False]) is None


def test_transitions():
    assert transitions([False, True, True, False]) == ([1, 1], [2, 1])


def test_transitions_skip_artifacts():
    assert transitions([False, None, True]) == ([0, 0], [0, 0])


def test_all_breaks_form_one_episode():
    assert episodes([True] * 7) == [7]