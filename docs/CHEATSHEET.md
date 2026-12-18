# Python for AI/ML · Cheat sheet

All the Python in this course on one page. The number in brackets is the chapter that teaches it.

## Running things [01, 07]

```bash
cd python-for-ai-ml                    # always run from the repo root
python3 path/to/file.py                # run a script            (Windows: py ...)
python3                                # the Python shell (>>>); exit() to leave
python3 -m venv .venv                  # build the box
source .venv/bin/activate              # step inside   (Windows: .venv\Scripts\Activate.ps1)
pip install -r requirements.txt        # rebuild the tools from the recipe card
python3 check.py 3                     # check a chapter
python3 -m fraudkit --help             # the finished system
```

## Values and types [02]

```python
count = 5000            # int        amount = 415.22    # float
merchant = "fuel"       # str        is_fraud = False   # bool
blank = None            # nothing (NOT zero)
type(amount)            # <class 'float'>
float("415.22"); int("9"); str(5000)       # convert
f"{amount:.2f}  {0.0274:.1%}  {merchant:<12}"   # f-strings: 2 places, percent, align
```

## Decisions [03]

```python
if amount is None:          ...    # check blanks first
elif amount > 300 and hour < 3:    ...
elif merchant in ("electronics", "online"):  ...
else:                       ...
# compare: ==  !=  <  <=  >  >=     combine: and  or  not     one = stores, two == asks
```

## Lists and loops [04]

```python
xs = [68.97, 227.64, 52.12]
xs[0]; xs[-1]; xs[0:2]; len(xs); sum(xs); min(xs); max(xs); xs.append(5.0)
for x in xs: ...
for i in range(3): ...                       # 0, 1, 2
for a, m in zip(amounts, merchants): ...     # side by side
big = [x for x in xs if x > 100]             # comprehension
while attempt <= 3 and not done: ...         # always give it an exit
```

## Dicts and JSON [05]

```python
txn = {"amount": 415.22, "merchant": "fuel"}
txn["amount"]; txn.get("country", "unknown"); "amount" in txn
for key, value in txn.items(): ...
counts[k] = counts.get(k, 0) + 1             # THE grouping pattern
import json
json.dumps(txn, indent=2); json.loads(text)
```

## Functions and tests [06, 12]

```python
def is_night(hour: int) -> bool:
    """True between 9 p.m. and 3 a.m."""
    return hour >= 21 or hour < 3

assert is_night(2) and not is_night(3)

import unittest
class IsNightTest(unittest.TestCase):
    def test_edge(self):
        self.assertFalse(is_night(3))

if __name__ == "__main__":
    main()
```

## Files and errors [07]

```python
import csv, sys
try:
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))       # list of dicts; every value is text
except FileNotFoundError:
    sys.exit(f"error: {path} not found. Are you in the repo root?")
```

## pandas and NumPy [08]

```python
import numpy as np, pandas as pd
a = np.array([1.0, 2.0]); a * 100; a[a > 1]; a.mean()
df = pd.read_csv("data/transactions.csv")
df.shape; df.head(); df.dtypes; df.isna().sum()
df[(df["hour"] < 3) & (df["merchant"] == "online")]     # & | ~ with brackets
df.groupby("merchant")["is_fraud"].mean()
df.dropna(subset=["amount"])
```

## Machine learning [09]

```python
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, precision_score, recall_score, confusion_matrix
X = pd.get_dummies(df[["amount", "hour", "merchant"]], columns=["merchant"]); y = df["is_fraud"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = RandomForestClassifier(random_state=42).fit(X_tr, y_tr)     # fit
pred = model.predict(X_te)                                           # predict
f1_score(y_te, pred)                                                 # score
model.predict_proba(X_te)[:, 1]                                      # probability of fraud
```

## Calling an LLM [10]

```python
import anthropic, os                      # key lives in ANTHROPIC_API_KEY, never in code
client = anthropic.Anthropic()
msg = client.messages.create(model="claude-sonnet-4-6", max_tokens=300,
                             messages=[{"role": "user", "content": prompt}])
msg.content[0].text; msg.usage.input_tokens; msg.usage.output_tokens     # reply + the meter
```

## Classes and dataclasses [11]

```python
class RuleChecker:
    def __init__(self, threshold=2):
        self.threshold = threshold
    def is_flagged(self, points):
        return points >= self.threshold

from dataclasses import dataclass
@dataclass(frozen=True)
class Payment:
    amount: float
    hour: int
    def __post_init__(self):
        if not 0 <= self.hour <= 23:
            raise ValueError("hour must be 0-23")

class DataError(Exception): ...           # your own error type
```

## Logging and settings [12]

```python
import logging, os
log = logging.getLogger(__name__)
log.info("loaded %d rows", 5000); log.warning("%d blanks", 83)
threshold = float(os.environ.get("FRAUDKIT_THRESHOLD", "0.5"))   # setting, with a default
```

## Saving and serving [13]

```python
import joblib
joblib.dump(model, "model.joblib"); model = joblib.load("model.joblib")   # only load your own files

from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()
class PaymentIn(BaseModel):
    amount: float = Field(gt=0)
    hour: int = Field(ge=0, le=23)
@app.post("/predict")
def predict(p: PaymentIn): return {"flagged": True}
# run: uvicorn.run(app, host="127.0.0.1", port=8000)   docs at /docs
```

## Reliability [14]

```python
for attempt in range(1, 4):                     # retry with backoff, then give up loudly
    try: return call()
    except TemporaryError:
        time.sleep(0.1 * 2 ** (attempt - 1))
raise RuntimeError("gave up after 3 attempts")
statistics.quantiles(timings_ms, n=100)[94]      # p95 latency
```
