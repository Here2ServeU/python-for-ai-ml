"""Chapter 01 build: your first program for an AI/ML system.

It prints a short report about the course dataset, using only print() and math.
The numbers are real: they describe data/transactions.csv.

Run it from the repo root:
    python3 chapter-01-hello-python/stage-1-local/hello_ai.py      (Windows: py ...)
"""

print("Hello, AI/ML world!")
print("I am a Python program. I read from top to bottom.")
print()                                   # an empty print() prints an empty line

print("Our dataset: card payments")
print("Total payments:", 5000)
print("Fraud payments:", 137)
print("Honest payments:", 5000 - 137)
print("Fraud rate (%):", round(137 / 5000 * 100, 2))
print()

print("If a lazy program always says 'not fraud', how often is it right?")
print("Its accuracy (%):", round((5000 - 137) / 5000 * 100, 1))
print("Remember that number. It looks great, and it is useless.")
