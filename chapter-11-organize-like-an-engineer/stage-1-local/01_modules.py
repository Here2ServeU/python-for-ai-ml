# Lesson 1 · import: use code from another file.
#
#     python3 chapter-11-organize-like-an-engineer/stage-1-local/01_modules.py

import math                          # a module that comes with Python
from statistics import median        # take just one name out of a module
import my_rules                      # OUR module: the file my_rules.py next to this one
from my_rules import is_night        # or take one function from it

print(math.sqrt(16))                 # 4.0
print(median([68.97, 227.64, 52.12]))  # 68.97
print(my_rules.is_big(415.22))       # True   (module_name.function_name)
print(is_night(2))                   # True
print(my_rules.BIG_AMOUNT)           # 300

# A PACKAGE is a FOLDER of modules with an __init__.py file inside.
# fraudkit/ at the repo root is a package. You will run it with: python3 -m fraudkit
