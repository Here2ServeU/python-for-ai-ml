# Lesson 4 · assert: a one-line test. If the claim is false, the program stops.
# Professional AI teams test every function. You start today.
#
#     python3 chapter-06-functions/stage-1-local/04_tiny_tests.py

def is_night(hour):
    return hour >= 21 or hour < 3

assert is_night(2) is True
assert is_night(21) is True
assert is_night(3) is False       # 3 a.m. is the first "day" hour
assert is_night(20) is False
print("all tests passed")

# Break it on purpose: change 'hour < 3' above to 'hour < 4', run again, read the error.
