# Lesson 3 · f-strings: put values inside text.
# Put an f before the quotes, then put any variable inside {curly brackets}.
#
#     python3 chapter-02-values-and-variables/stage-1-local/03_fstrings.py

txn_id = "T00004"
amount = 415.22
merchant = "electronics"

print(f"{txn_id} spent ${amount} at {merchant}")
print(f"Twice that is ${amount * 2}")
print(f"Rounded to 2 places: ${amount * 1.1:.2f}")      # :.2f -> 2 decimal places
print(f"Fraud rate: {137 / 5000:.2%}")                  # :.2% -> a percentage
