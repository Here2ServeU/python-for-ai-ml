# Lesson 3 · and / or / not: combine questions.
#
#     python3 chapter-03-making-decisions/stage-1-local/03_and_or_not.py

hour = 2
merchant = "electronics"

is_night = hour >= 21 or hour < 3                        # either one is enough
risky_shop = merchant == "electronics" or merchant == "online"
print(is_night)                       # True
print(risky_shop)                     # True
print(is_night and risky_shop)        # both must be True  -> True
print(not is_night)                   # flips True to False -> False

# "in" asks: is this value somewhere in that group?
print(merchant in ("electronics", "online"))   # True
