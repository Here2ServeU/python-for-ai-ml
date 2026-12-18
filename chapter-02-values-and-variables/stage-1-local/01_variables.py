# Lesson 1 · A variable is a labelled box that holds a value.
#
#     python3 chapter-02-values-and-variables/stage-1-local/01_variables.py

amount = 415.22             # put 415.22 in a box labelled "amount"
merchant = "electronics"    # text goes in quotes
hour = 9

print(amount)
print(merchant)
print(hour)

# You can change what is in the box. The newest value wins.
hour = 10
print(hour)                 # 10

# You can use boxes to fill other boxes.
fee = amount * 0.02         # a 2% card fee
print(fee)
