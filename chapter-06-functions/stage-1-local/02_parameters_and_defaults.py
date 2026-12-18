# Lesson 2 · Many inputs, default values, and named arguments.
#
#     python3 chapter-06-functions/stage-1-local/02_parameters_and_defaults.py

def card_fee(amount, rate=0.02):        # rate has a DEFAULT: used if you don't give one
    return round(amount * rate, 2)

print(card_fee(415.22))                 # 8.3   (uses rate=0.02)
print(card_fee(415.22, 0.03))           # 12.46 (your rate wins)
print(card_fee(amount=415.22, rate=0.01))   # named arguments: clearest of all

# A function can return several things at once (as a "tuple").
def min_and_max(values):
    return min(values), max(values)

low, high = min_and_max([68.97, 227.64, 52.12])
print(low, high)                        # 52.12 227.64
