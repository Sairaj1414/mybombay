"""Topic gate (owner rule 27): python3 tools/score.py NAME CLASH DAY FRAME SEND ORIGINAL TIGHT -> prints PASS or SKIP (exit 1). Run before making a Reel."""
import sys
MAX = {"famous name": 20, "clash or shock": 20, "affects the viewer's day": 15, "first frame": 15, "reason to send": 10, "original": 10, "tight": 10}


def judge(p):
    assert len(p) == 7 and all(0 <= x <= m for x, m in zip(p, MAX.values())), f"give 7 numbers, max {MAX}"
    # 91 Reels of 20-29 Dec 2026: first four >= 35 -> 12 of 27 passed 1,000 views; below 35 -> 1 of 64
    return sum(p), sum(p) >= 65 and sum(p[:4]) >= 35


if __name__ == "__main__":
    assert judge([20, 20, 0, 15, 5, 5, 5]) == (70, True) and judge([0, 0, 15, 15, 10, 10, 10]) == (60, False) and judge([10, 0, 15, 5, 10, 10, 10])[1] is False
    total, ok = judge([int(x) for x in sys.argv[1:]])
    print(f"SCORE {total}/100", "PASS" if ok else "SKIP: needs 65, with 35 from the first four")
    sys.exit(not ok)
