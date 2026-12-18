# Lesson 2 · A class is a blueprint. An object is one thing built from it.
# Classes bundle SETTINGS (attributes) with ACTIONS (methods) that use them.
#
#     python3 chapter-11-organize-like-an-engineer/stage-1-local/02_classes.py


class RuleChecker:
    """Flags payments that show enough warning signs."""

    def __init__(self, big_amount=300, threshold=2):   # runs when you build an object
        self.big_amount = big_amount                    # self = "this particular object"
        self.threshold = threshold
        self.checked = 0                                # objects can remember things

    def points(self, amount, hour, merchant):           # a method: a function inside a class
        p = 0
        if amount is not None and amount > self.big_amount:
            p += 1
        if hour >= 21 or hour < 3:
            p += 1
        if merchant in ("electronics", "online"):
            p += 1
        return p

    def is_flagged(self, amount, hour, merchant):
        self.checked += 1
        return self.points(amount, hour, merchant) >= self.threshold


strict = RuleChecker(threshold=1)       # two objects from ONE blueprint,
relaxed = RuleChecker(threshold=3)      # each with its own settings

print(strict.is_flagged(68.97, 12, "online"))      # True  (1 sign is enough)
print(relaxed.is_flagged(68.97, 12, "online"))     # False (needs all 3)
print(strict.checked, relaxed.checked)             # 1 1
print(type(strict).__name__)                       # RuleChecker
