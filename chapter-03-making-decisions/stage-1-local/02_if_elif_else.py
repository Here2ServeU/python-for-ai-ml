# Lesson 2 · if / elif / else: let the program choose.
#
#     python3 chapter-03-making-decisions/stage-1-local/02_if_elif_else.py

amount = 415.22

if amount > 1000:
    print("huge purchase")       # these lines are INDENTED (4 spaces).
elif amount > 300:               # indented lines belong to the line above with a colon :
    print("big purchase")
else:
    print("normal purchase")

print("done")                    # not indented, so it always runs
