"""How often does a "yours / undecided / theirs" label come out wrong after N asks? Exact, no simulation.

An AI names a shop in some true share of its answers. You ask N times, count, and put a label on it.
python3 enough_asks.py               the table
python3 enough_asks.py --plan 4 10   named 4 times in 10 asks: is that enough to put a label on it?
"""
import math
import sys

LOW, HIGH = 1 / 3, 2 / 3  # below a third: theirs, above two thirds: yours, on or between the lines: undecided
STEP, CAP, Z = 5, 60, 1.28  # ask in fives, never more than 60, interval of about 80%


def label(share):
    return "theirs" if share < LOW else "yours" if share > HIGH else "undecided"


def chance(k, n, p):
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def interval(k, n, z=Z):
    """Wilson interval for k named out of n."""
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def clear(k, n):
    """True when the whole interval sits inside one label."""
    lo, hi = interval(k, n)
    return label(lo) == label(hi)


def fixed(p, n):
    """Chance of the wrong label when you always ask n times."""
    return sum(chance(k, n, p) for k in range(n + 1) if label(k / n) != label(p)), float(n)


def until_clear(p, step=STEP, cap=CAP):
    """Chance of the wrong label, and the average number of asks, when you stop as soon as it is clear."""
    open_, wrong, asks, n = {0: 1.0}, 0.0, 0.0, 0
    while open_:
        n, nxt = n + step, {}
        for k, w in open_.items():
            for j in range(step + 1):
                nxt[k + j] = nxt.get(k + j, 0.0) + w * chance(j, step, p)
        open_ = {}
        for k, w in nxt.items():
            if clear(k, n) or n >= cap:
                asks += w * n
                wrong += w * (label(k / n) != label(p))
            else:
                open_[k] = w
    return wrong, asks


if __name__ == "__main__":
    if sys.argv[1:2] == ["--plan"]:
        try:
            k, n = map(int, sys.argv[2:])
        except ValueError:
            k, n = -1, 0
        if not 0 <= k <= n or n < 1:
            sys.exit("usage: --plan NAMED ASKS, for example --plan 4 10")
        lo, hi = interval(k, n)
        print(f"named {k} of {n}: {label(k / n)}, true share likely {lo:.0%} to {hi:.0%}:", "clear enough" if clear(k, n) else "ask again")
        sys.exit()
    shares = [0.05, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 0.95]
    rules = [("6 asks", lambda p: fixed(p, 6)), ("10 asks", lambda p: fixed(p, 10)), ("20 asks", lambda p: fixed(p, 20)), ("60 asks", lambda p: fixed(p, 60)), ("until clear", until_clear)]
    print("| true share | right label |" + "".join(f" {r} |" for r, _ in rules) + "\n|---|---|" + "---|" * len(rules))
    tot = {r: [0.0, 0.0] for r, _ in rules}
    for p in shares:
        cells = []
        for r, f in rules:
            w, a = f(p)
            tot[r][0] += w / len(shares)
            tot[r][1] += a / len(shares)
            cells.append(f" {w:.0%} |" if r != "until clear" else f" {w:.0%} ({a:.0f} asks) |")
        print(f"| {p:.0%} | {label(p)} |" + "".join(cells))
    print("| average | |" + "".join(f" {w:.0%} ({a:.0f} asks) |" for w, a in tot.values()))
