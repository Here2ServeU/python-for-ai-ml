# Lesson 3 · The four moves you will use every day: filter, count, group, clean.
#
#     python3 chapter-08-pandas-and-numpy/stage-1-local/03_filter_group_clean.py
import pandas as pd

df = pd.read_csv("data/transactions.csv")

# FILTER: keep rows that answer True
fraud = df[df["is_fraud"] == 1]
print(len(fraud), "fraud rows")
night_electronics = df[(df["hour"] < 3) & (df["merchant"] == "electronics")]  # & means "and"
print(len(night_electronics), "late-night electronics rows")

# COUNT missing values in every column
print(df.isna().sum())

# GROUP: one line does what took a whole loop in Chapter 05
print(df.groupby("merchant")["is_fraud"].mean().round(3))

# CLEAN: drop rows with a blank amount (and see how many we lost)
clean = df.dropna(subset=["amount"])
print(len(df), "->", len(clean), "rows after dropping blank amounts")
