# Lesson 2 · Every value has a TYPE. The type decides what you can do with it.
#
#     python3 chapter-02-values-and-variables/stage-1-local/02_types.py

print(type(5000))           # int   -> a whole number
print(type(415.22))         # float -> a number with a decimal point
print(type("online"))       # str   -> text (a "string" of letters)
print(type(True))           # bool  -> True or False (yes or no)
print(type(None))           # None  -> "nothing here" (a blank value)

# Same-looking values, different types:
print(2 + 3)                # 5     (numbers add)
print("2" + "3")            # 23    (text sticks together)

# Real data files give you TEXT. Turn it into a number before you do math.
text_amount = "415.22"
real_amount = float(text_amount)
print(real_amount * 2)      # 830.44

# A blank cell in a file arrives as empty text "". It is NOT zero.
print(repr(""))             # '' : repr() shows you the quotes so you can see it is empty
