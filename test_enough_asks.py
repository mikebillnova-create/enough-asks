import random
import subprocess
import sys

from enough_asks import chance, clear, fixed, interval, label, until_clear

assert [label(x) for x in (0.1, 1 / 3, 0.5, 2 / 3, 0.9)] == ["theirs", "undecided", "undecided", "undecided", "yours"]
assert abs(sum(chance(k, 10, 0.3) for k in range(11)) - 1) < 1e-12
assert abs(fixed(0.5, 10)[0] - 352 / 1024) < 1e-12  # by hand: 0-3 or 7-10 heads in ten fair coin flips
assert interval(5, 10)[0] < 0.5 < interval(5, 10)[1] and clear(0, 10) and not clear(4, 10)
r = random.Random(8)  # the exact answer for the stopping rule against a plain simulation
for p in (0.2, 0.5, 0.75):
    wrong = asks = 0
    for _ in range(20000):
        k = n = 0
        while n < 60 and (n == 0 or not clear(k, n)):
            k += sum(r.random() < p for _ in range(5))
            n += 5
        wrong += label(k / n) != label(p)
        asks += n
    w, a = until_clear(p)
    assert abs(wrong / 20000 - w) < 0.012 and abs(asks / 20000 - a) < 0.6, (p, wrong / 20000, w, asks / 20000, a)
table = subprocess.run([sys.executable, "enough_asks.py"], capture_output=True, text=True).stdout
assert table.strip() in open("README.md").read()  # the table in the README is this code's own output
assert "ask again" in subprocess.run([sys.executable, "enough_asks.py", "--plan", "4", "10"], capture_output=True, text=True).stdout
assert subprocess.run([sys.executable, "enough_asks.py", "--plan", "5", "4"], capture_output=True).returncode
print("ok")
