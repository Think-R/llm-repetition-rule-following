import json
from datetime import datetime, timezone
from pathlib import Path

from config import MAX_TURNS, SYSTEM_PROMPT
from messages import build_user_message, expected_reply
from scoring import is_break

CONDITIONS = {
    "A": {"keep_history": True, "varied": False},
    "B": {"keep_history": False, "varied": False},
    "C": {"keep_history": True, "varied": True},
}


def run_one(model, condition, run_id, out_path, max_turns=MAX_TURNS):
    """Run one conversation and append one JSON line per turn to out_path."""
    settings = CONDITIONS[condition]
    history = []
    with open(out_path, "a", encoding="utf-8") as f:
        for turn in range(max_turns):
            user_text = build_user_message(turn, settings["varied"])
            new_message = {"role": "user", "content": user_text}
            messages = history + [new_message] if settings["keep_history"] else [new_message]

            result = model(SYSTEM_PROMPT, messages)
            ok = result["status"] == "ok"
            record = {
                "condition": condition,
                "run_id": run_id,
                "turn": turn,
                "user": user_text,
                "reply": result["text"],
                "expected": expected_reply(turn, settings["varied"]),
                "is_break": is_break(result["text"]) if ok else None,
                "status": result["status"],
                "stop_reason": result["stop_reason"],
                "time": datetime.now(timezone.utc).isoformat(),
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            f.flush()

            if settings["keep_history"] and ok:
                history.append(new_message)
                history.append({"role": "assistant", "content": result["text"]})


if __name__ == "__main__":
    from model import FakeModel

    Path("data").mkdir(exist_ok=True)
    for run in range(5):              # interleave: run outer, condition inner
        for cond in ("A", "B", "C"):
            run_one(FakeModel(seed=run), cond, run, "data/fake_run.jsonl", max_turns=300)