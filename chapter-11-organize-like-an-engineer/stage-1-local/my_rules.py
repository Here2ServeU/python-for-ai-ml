# Lesson 1 (part 1) · A MODULE is just a .py file whose functions other files can use.
# This file is not meant to be run. 01_modules.py imports it.

BIG_AMOUNT = 300


def is_night(hour):
    return hour >= 21 or hour < 3


def is_big(amount):
    return amount is not None and amount > BIG_AMOUNT
