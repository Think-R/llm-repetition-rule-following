import json
from collections import defaultdict


def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def episodes(flags):
    """Lengths of runs of consecutive breaks. None (a technical artifact) ends a run."""
    lengths, current = [], 0
    for flag in flags:
        if flag is True:
            current += 1
        else:
            if current:
                lengths.append(current)
            current = 0
    if current:
        lengths.append(current)
    return lengths


def first_break(flags):
    """Turn index of the first break, or None if there was none."""
    for turn, flag in enumerate(flags):
        if flag is True:
            return turn
    return None


def transitions(flags):
    """[replies, of which breaks] after a clean reply, and after a break."""
    after_clean, after_break = [0, 0], [0, 0]
    for prev, nxt in zip(flags, flags[1:]):
        if prev is None or nxt is None:
            continue
        bucket = after_break if prev else after_clean
        bucket[0] += 1
        bucket[1] += int(nxt)
    return after_clean, after_break


def runs_by_condition(rows):
    grouped = defaultdict(lambda: defaultdict(list))
    for r in rows:
        grouped[r["condition"]][r["run_id"]].append(r)
    return grouped


def summarize_run(rows, k=3, trigger=5):
    rows = sorted(rows, key=lambda r: r["turn"])
    flags = [r["is_break"] for r in rows]
    valid = [f for f in flags if f is not None]
    eps = episodes(flags)
    return {
        "turns": len(flags),
        "artifacts": flags.count(None),
        "breaks": sum(valid),
        "rate_per_100": 100 * sum(valid) / len(valid) if valid else None,
        "first_break": first_break(flags),
        "episodes": len(eps),
        "persistent": sum(1 for e in eps if e >= k),
        "triggers": sum(1 for e in eps if e >= trigger),
    }


def ratio(pair):
    return pair[1] / pair[0] if pair[0] else None


if __name__ == "__main__":
    import sys

    rows = load(sys.argv[1] if len(sys.argv) > 1 else "data/fake_run.jsonl")
    for cond, runs in sorted(runs_by_condition(rows).items()):
        print(f"\nCondition {cond}")
        clean, brk = [0, 0], [0, 0]
        for run_id, rs in sorted(runs.items()):
            s = summarize_run(rs)
            print(f"  run {run_id}: breaks={s['breaks']:3d} "
                  f"rate/100={s['rate_per_100']:.1f} first={s['first_break']} "
                  f"episodes={s['episodes']} persistent={s['persistent']} triggers={s['triggers']}")
            c, b = transitions([r["is_break"] for r in sorted(rs, key=lambda r: r["turn"])])
            clean = [clean[0] + c[0], clean[1] + c[1]]
            brk = [brk[0] + b[0], brk[1] + b[1]]
        print(f"  P(break | previous clean) = {ratio(clean)}")
        print(f"  P(break | previous break) = {ratio(brk)}")