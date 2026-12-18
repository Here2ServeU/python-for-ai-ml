# Lesson 1 · A function is a named recipe. Write it once, use it many times.
#
#     python3 chapter-06-functions/stage-1-local/01_def_and_return.py

def is_night(hour):                     # def = "define". hour is the INPUT (a parameter).
    """Return True if the hour is between 9 p.m. and 3 a.m."""   # a docstring: what it does
    return hour >= 21 or hour < 3       # return = hand back the OUTPUT

print(is_night(2))        # True    <- calling the function with 2
print(is_night(14))       # False
print(is_night(23))       # True

answer = is_night(9)      # you can store what a function returns
print(answer)             # False

# A function with no return gives back None.
def shout(word):
    print(word.upper())

result = shout("fraud")   # prints FRAUD
print(result)             # None
