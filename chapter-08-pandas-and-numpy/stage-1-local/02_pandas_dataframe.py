# Lesson 2 · A pandas DataFrame is a spreadsheet inside Python.
#
#     python3 chapter-08-pandas-and-numpy/stage-1-local/02_pandas_dataframe.py
import pandas as pd           # "pd" is the nickname everyone uses

df = pd.read_csv("data/transactions.csv")   # one line replaces Chapter 07's whole loader

print(df.shape)               # (rows, columns)
print(df.head(3))             # the first 3 rows
print(df.dtypes)              # the type of every column (pandas guessed them for you)
print(df["amount"].head(3))   # one column (a "Series")
print(df.loc[0, "merchant"])  # one cell: row 0, column "merchant"
