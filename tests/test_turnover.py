"""
Offline tests for the turnover limit and the negative-edge size limit (pipeline/pm.py).
Run:  python -m pytest tests/  (or)  python tests/test_turnover.py
"""
import os
import random
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["PIPELINE_ROOT"] = tempfile.mkdtemp()

from pipeline import pm  # noqa: E402

SEC = ["Energy", "Technology", "Financials", "Utilities", "Health Care", "Materials", "Industrials"]


def test_negative_edge_names_get_half_size():
    names = [f"T{i}" for i in range(16)]
    sec = {t: SEC[i % 7] for i, t in enumerate(names)}
    vol = {t: 0.15 if i < 2 else 0.4 for i, t in enumerate(names)}            # T0 and T1 are the steadiest: would get 10%
    edge = {t: 2.0 for t in names} | {"T0": -1.0}
    w, _ = pm.size(names, vol, sec, {s: [0, 30] for s in SEC}, strength=edge)
    assert w["T0"] <= pm.NEG_EDGE_MAX + 0.01 and w["T1"] > 9 and abs(sum(w.values()) - 100) < 0.1


def test_small_changes_pass_untouched():
    target = {"A": 50.0, "B": 50.0}
    assert pm.limit_turnover(target, {"A": 60.0, "B": 40.0}, set(), {}, {}, {}) == (target, [])


def test_weakest_sold_first_and_strongest_bought_first():
    old = {f"O{i}": 10.0 for i in range(10)}
    new = {f"N{i}": 10.0 for i in range(10)}
    sec = {t: SEC[i % 7] for i, t in enumerate(list(old) + list(new))}
    edge = {f"O{i}": i for i in range(10)} | {f"N{i}": 10 + i for i in range(10)}
    w, notes = pm.limit_turnover(new, old, set(), sec, {s: [0, 40] for s in SEC}, edge)
    assert "O0" not in w and "O1" not in w and w["O2"] == 5.0 and w["O9"] == 10.0          # 25% sold, weakest first
    assert w["N9"] == w["N8"] == 10.0 and w["N7"] == 5.0 and "N0" not in w
    assert any("kept for now" in n for n in notes) and any("not bought yet" in n for n in notes)


def test_forced_sells_come_on_top():
    old = {f"O{i}": 10.0 for i in range(10)}
    new = {f"N{i}": 10.0 for i in range(10)}
    sec = {t: SEC[i % 7] for i, t in enumerate(list(old) + list(new))}
    edge = {f"O{i}": i for i in range(10)}
    w, _ = pm.limit_turnover(new, old, {"O9", "O8"}, sec, {s: [0, 40] for s in SEC}, edge)
    assert not {"O9", "O8", "O0", "O1"} & set(w) and w["O2"] == 5.0


def test_random_books_always_come_out_valid():
    rng = random.Random(1)
    for _ in range(3000):
        names = [f"T{i}" for i in range(40)]
        sec = {t: rng.choice(SEC) for t in names}
        ranges = {s: [0, rng.choice([5, 10, 18, 25])] for s in SEC}
        edge = {t: rng.uniform(-4, 6) for t in names}

        def book(k, top, ceilings):
            w, by = {}, {}
            for t in rng.sample(names, k):
                x = rng.uniform(3, top)
                if sum(w.values()) + x > 100 or ceilings and by.get(sec[t], 0) + x > ranges[sec[t]][1]:
                    continue
                w[t] = x
                by[sec[t]] = by.get(sec[t], 0) + x
            w["SPY"] = 100 - sum(w.values())
            return w
        cur, tgt = book(20, 13, False), book(20, 10, True)
        forced = {t for t in cur if t != "SPY" and rng.random() < 0.1}
        w, notes = pm.limit_turnover(tgt, cur, forced, sec, ranges, edge)
        assert abs(sum(w.values()) - 100) < 0.2 and min(w.values()) >= 0
        assert all(x <= pm.POS_MAX + 0.01 for t, x in w.items() if t != "SPY")
        for s in SEC:
            assert sum(x for t, x in w.items() if t != "SPY" and sec[t] == s) <= ranges[s][1] + 0.05
        assert not [t for t in forced if t in w and t not in tgt]
        if notes:                                  # chosen sells stay inside the limit
            must = sum(cur[t] for t in forced if t not in tgt)
            must += sum(max(0, cur[t] - w.get(t, 0)) for t in cur if t != "SPY" and (t not in forced or t in tgt) and (
                cur[t] > pm.POS_MAX or sum(x for u, x in cur.items() if u != "SPY" and sec[u] == sec[t]) > ranges[sec[t]][1]))
            assert sum(max(0, cur[t] - w.get(t, 0)) for t in cur) <= pm.TURNOVER_CAP + must + 0.1


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
