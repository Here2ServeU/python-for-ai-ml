# Lesson 3 · Two handy tricks you will see in EVERY AI code example.
#
#     python3 chapter-04-lists-and-loops/stage-1-local/03_zip_and_comprehensions.py

amounts = [68.97, 227.64, 52.12, 415.22]
merchants = ["online", "electronics", "grocery", "electronics"]

# zip walks through two lists side by side, like reading across a row.
for amount, merchant in zip(amounts, merchants):
    print(merchant, amount)

# A list comprehension builds a new list in ONE line.
# Read it as English: "each amount, for each amount in amounts, if it is over 100".
big = [amount for amount in amounts if amount > 100]
print(big)

in_cents = [round(amount * 100) for amount in amounts]
print(in_cents)
