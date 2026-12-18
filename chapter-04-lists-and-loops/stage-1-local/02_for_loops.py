# Lesson 2 · A for loop does the same steps for every item.
#
#     python3 chapter-04-lists-and-loops/stage-1-local/02_for_loops.py

amounts = [68.97, 227.64, 52.12, 415.22, 129.45]

for amount in amounts:            # "for each amount in the list..."
    print(f"checking ${amount}")  # ...do the indented lines

# Count while you loop.
big = 0
for amount in amounts:
    if amount > 300:
        big = big + 1
print(f"{big} big payment(s)")

# range(n) gives the numbers 0, 1, 2 ... n-1. Handy for counting.
for i in range(3):
    print("attempt", i + 1)
