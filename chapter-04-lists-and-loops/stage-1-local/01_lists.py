# Lesson 1 · A list holds many values, in order.
#
#     python3 chapter-04-lists-and-loops/stage-1-local/01_lists.py

amounts = [68.97, 227.64, 52.12, 415.22]

print(amounts)          # the whole list
print(len(amounts))     # how many items: 4
print(amounts[0])       # the FIRST item. Python counts from 0!
print(amounts[1])       # the second item
print(amounts[-1])      # the LAST item (count backwards from the end)
print(amounts[0:2])     # a slice: items 0 and 1 (stops BEFORE 2)

amounts.append(129.45)  # add one to the end
print(amounts)
print(sum(amounts), min(amounts), max(amounts))
