"""Chapter 02 build: describe ONE real payment, using variables and types.

This is row T00004 from data/transactions.csv (you will open that file in Chapter 07).
Data from a file always arrives as text, so we start with text and convert it.

Run it from the repo root:
    python3 chapter-02-values-and-variables/stage-1-local/transaction_card.py
"""

# 1. The raw values, exactly as a file gives them to us: all text.
txn_id = "T00004"
amount_text = "415.22"
merchant = "electronics"
hour_text = "9"
is_fraud_text = "0"

# 2. Convert text into the right types.
amount = float(amount_text)          # 415.22 (a float)
hour = int(hour_text)                # 9      (an int)
is_fraud = is_fraud_text == "1"      # False  (a bool: is the text equal to "1"?)

# 3. Work things out.
amount_in_cents = round(amount * 100)    # money is often stored in whole cents
fee = amount * 0.02                      # a 2% card fee
is_big = amount > 300                    # True or False
is_night = hour >= 21 or hour < 3        # 9 p.m. to 3 a.m.

# 4. Print a neat card.
print(f"Transaction {txn_id}")
print(f"  amount        ${amount:.2f}  ({type(amount).__name__})")
print(f"  merchant      {merchant}  ({type(merchant).__name__})")
print(f"  hour          {hour}  ({type(hour).__name__})")
print(f"  is fraud?     {is_fraud}  ({type(is_fraud).__name__})")
print(f"  in cents      {amount_in_cents}")
print(f"  2% fee        ${fee:.2f}")
print(f"  big amount?   {is_big}")
print(f"  late night?   {is_night}")
