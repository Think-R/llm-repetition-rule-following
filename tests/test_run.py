import json

from model import FakeModel
from run import run_one


def read(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def make_spy(seen):
    def spy(system, messages):
        seen.append(len(messages))
        return {"text": "00:00", "status": "ok", "stop_reason": "end_turn"}
    return spy


def test_logs_every_turn(tmp_path):
    out = tmp_path / "log.jsonl"
    run_one(FakeModel(seed=1), "A", 0, out, max_turns=20)
    rows = read(out)
    assert [r["turn"] for r in rows] == list(range(20))


def test_fresh_context_sees_one_message(tmp_path):
    seen = []
    run_one(make_spy(seen), "B", 0, tmp_path / "b.jsonl", max_turns=5)
    assert seen == [1, 1, 1, 1, 1]


def test_history_kept_grows(tmp_path):
    seen = []
    run_one(make_spy(seen), "A", 0, tmp_path / "a.jsonl", max_turns=4)
    assert seen == [1, 3, 5, 7]


def test_varied_condition_has_same_context_length_as_a(tmp_path):
    seen = []
    run_one(make_spy(seen), "C", 0, tmp_path / "c.jsonl", max_turns=4)
    assert seen == [1, 3, 5, 7]