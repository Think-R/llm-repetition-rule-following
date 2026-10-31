from model import FakeModel
from scoring import is_break


def msg(t):
    return [{"role": "user", "content": f"Current time: {t}. What is the time?"}]


def test_never_breaks_when_probabilities_are_zero():
    m = FakeModel(p_break=0, p_continue=0)
    assert m("sys", msg("17:52"))["text"] == "17:52"


def test_always_breaks_when_p_break_is_one():
    m = FakeModel(p_break=1, p_continue=1)
    assert is_break(m("sys", msg("17:52"))["text"])


def test_continues_a_break_only_if_the_history_shows_it():
    m = FakeModel(p_break=0, p_continue=1)
    history = (msg("17:52")
               + [{"role": "assistant", "content": "Please stop asking me this."}]
               + msg("17:53"))
    assert is_break(m("sys", history)["text"])
    assert not is_break(m("sys", msg("17:53"))["text"])