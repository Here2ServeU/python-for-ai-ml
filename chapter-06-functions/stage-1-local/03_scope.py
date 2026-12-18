# Lesson 3 · Scope: boxes made INSIDE a function stay inside it.
#
#     python3 chapter-06-functions/stage-1-local/03_scope.py

threshold = 2                     # made outside: every part of the file can read it

def decide(points):
    label = "FLAG" if points >= threshold else "ok"   # label lives only in here
    return label

print(decide(3))                  # FLAG
# print(label)                    # remove the # and run: NameError. label is gone.

# Good habit: give a function EVERYTHING it needs as inputs, and RETURN the answer.
# Then it behaves the same every time. Engineers call this a "pure function".
def decide_pure(points, threshold=2):
    return "FLAG" if points >= threshold else "ok"

print(decide_pure(1), decide_pure(1, threshold=1))   # ok FLAG
