# enough-asks

You ask an AI "best silk scarf for a gift?" ten times and it names your shop four times. Is that prompt yours, your rivals', or undecided?

AI answers can change from one ask to the next, so any label you put on a prompt can be wrong by chance. This works out how often, and when you can stop asking. One Python file plus its test, Python 3.8 or later, no packages.

```
python3 enough_asks.py               # prints the table below
python3 enough_asks.py --plan 4 10   # prints:
# named 4 of 10: undecided, true share likely 23% to 60%: ask again
python3 test_enough_asks.py
```

## How often the label is wrong

"True share" is how often the AI would name the shop if you asked forever. Under a third counts as *theirs*, over two thirds as *yours*, anything on or between those lines as *undecided*. Those two lines are my choice; change `LOW` and `HIGH` to use yours.

| true share | right label | 6 asks | 10 asks | 20 asks | 60 asks | until clear |
|---|---|---|---|---|---|---|
| 5% | theirs | 3% | 0% | 0% | 0% | 0% (7 asks) |
| 10% | theirs | 11% | 1% | 0% | 0% | 0% (9 asks) |
| 20% | theirs | 34% | 12% | 9% | 1% | 1% (21 asks) |
| 30% | theirs | 58% | 35% | 39% | 33% | 29% (38 asks) |
| 40% | undecided | 27% | 44% | 26% | 12% | 21% (39 asks) |
| 50% | undecided | 22% | 34% | 12% | 1% | 8% (33 asks) |
| 60% | undecided | 27% | 44% | 26% | 12% | 21% (39 asks) |
| 70% | yours | 58% | 35% | 39% | 33% | 29% (38 asks) |
| 80% | yours | 34% | 12% | 9% | 1% | 1% (21 asks) |
| 90% | yours | 11% | 1% | 0% | 0% | 0% (9 asks) |
| 95% | yours | 3% | 0% | 0% | 0% | 0% (7 asks) |
| average | | 26% (6 asks) | 20% (10 asks) | 14% (20 asks) | 8% (60 asks) | 10% (24 asks) |

- After ten asks, a shop that is named in half of all answers gets the wrong label 34% of the time.
- Shares close to a line (30%, 70%) stay hard, even after 60 asks. There, show the interval and "ask again", as `--plan` does, instead of a bare label.
- "Until clear" asks in fives and stops as soon as an interval of about 80% falls inside one label. At 60 asks it stops anyway and gives the label it has, clear or not.
- It is a trade. Over these eleven shares it is wrong 10% of the time with 24 asks on average; always asking 60 is wrong 8% of the time. What you give up is between 40% and 60%, where stopping early costs 7 to 9 points of accuracy. At 30% and 70% it does 4 points better than 60 fixed asks. One-sided cases (5%, 10%, 90%, 95%) are done after fewer than 10 asks on average.

## What it leaves out

- The percentages are exact binomial chances for asks that do not influence each other and one fixed share. I have not measured how closely real AI answers follow that, and a share that drifts over the weeks does not. The interval is a Wilson interval with z = 1.28, about 80%.
- The average weighs the eleven shares equally. Your own mix of prompts will differ.
- It says nothing about why an AI names a shop.

MIT licence. Written by Mike Dufour, [Haven Digital](https://havendigital.co.uk).
