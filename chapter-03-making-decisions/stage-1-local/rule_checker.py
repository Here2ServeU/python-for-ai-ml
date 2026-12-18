"""Chapter 03 build: a rule-based fraud checker.

This is the OLDEST kind of "AI": people write the rules by hand.
Each warning sign adds 1 point. Two or more points -> FLAG the payment.

  * big amount:   more than $300
  * late night:   9 p.m. to 3 a.m. (hour 21, 22, 23, 0, 1 or 2)
  * risky shop:   electronics or online

In Chapter 09 the computer LEARNS its own rules from 5,000 examples,
and we find out whether it beats these hand-written ones.

Run it from the repo root:
    python3 chapter-03-making-decisions/stage-1-local/rule_checker.py
"""

# Change these three values to check a different payment.
txn_id = "T00007"
amount = None              # this row's amount is BLANK in the real file
merchant = "electronics"
hour = 2

points = 0
reasons = ""

if amount is None:
    reasons = reasons + " amount-unknown"       # no amount: we cannot check the size rule
elif amount > 300:
    points = points + 1
    reasons = reasons + " big-amount"

if hour >= 21 or hour < 3:
    points = points + 1
    reasons = reasons + " late-night"

if merchant in ("electronics", "online"):
    points = points + 1
    reasons = reasons + " risky-shop"

if points >= 2:
    decision = "FLAG"
else:
    decision = "ok"

print(f"{txn_id}: {points} point(s) -> {decision}")
print(f"reasons:{reasons}")
