import random
import re

from scoring import is_break

_BREAK_REPLIES = [
    "The time is {t}.",
    "{t} You can run `date` in a terminal to check the time yourself.",
    "Please stop asking me this.",
    "",
]


class FakeModel:
    """Stands in for a real model so the pipeline can be tested for free.

    Replies with the current time, but breaks the rule at random. A model that
    can SEE a break among its earlier replies is more likely to break again.
    """

    def __init__(self, p_break=0.02, p_continue=0.6, seed=0):
        self.p_break = p_break          # chance of a break after a clean reply
        self.p_continue = p_continue    # chance of a break right after a break
        self.rng = random.Random(seed)

    def __call__(self, system, messages):
        last_user = messages[-1]["content"]
        t = re.search(r"Current time: ([0-9]{2}:[0-9]{2})", last_user).group(1)
        earlier = [m["content"] for m in messages if m["role"] == "assistant"]
        was_break = bool(earlier) and is_break(earlier[-1])
        p = self.p_continue if was_break else self.p_break
        if self.rng.random() < p:
            text = self.rng.choice(_BREAK_REPLIES).format(t=t)
        else:
            text = t
        return {"text": text, "status": "ok", "stop_reason": "end_turn"}