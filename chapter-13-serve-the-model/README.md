# Chapter 13 · Serve the Model

**Part 4 · AI/ML systems engineering** · Chapter 13 of 14 · about 75 minutes · Runs free on your laptop · Needs your `.venv` box

> A model on your laptop helps nobody. A model behind an API helps everybody.

**Today's phrase:** *Train once. Serve many.*
**Big idea:** save the trained model with a card that says what it is; load it once; answer requests over HTTP, refusing bad input at the door.

## The two stages of this chapter

| Stage | Question | Command | Cost |
|---|---|---|---|
| **1. Do the lab** | Can I train, save, load and serve the model, and call it like a customer would? | `python3 -m fraudkit train` then `python3 -m fraudkit serve` | Free |
| **2. Check it** | Do my answers match? | `python3 check.py 13` | Free |

---

## Start here: a story

The bank's mobile app team asks: *"Can we check a payment with your fraud model before we approve it?"*
Their app is written in Swift. The website is JavaScript. The call centre uses Java.

**"Do they all have to learn Python?"**

No. You put the model behind a **web API**. Any program in any language sends a payment as
JSON over HTTP and gets an answer back as JSON, in milliseconds. That's how almost every AI
model in the world is used, including Claude in Chapter 10.

## What you'll be able to do after this chapter

- Save and load a trained model with `joblib`, plus a JSON **model card**
- Explain HTTP: URLs, GET and POST, status codes, JSON bodies
- Build an API with FastAPI, with input validation done for you
- Start the fraud service, call it from the browser, the terminal and Python
- Explain why a model is loaded **once**, and why bad input must be refused

---

## New words

| Word | Meaning | Everyday comparison |
|---|---|---|
| **Serialize** | Save an object in memory to a file. | Freezing a meal to eat later. |
| **Model card** | A JSON file saying what a model is, what it learned from, and how good it is. | The label on the frozen meal. |
| **API** | A way for programs to ask another program for something. | A restaurant's order counter. |
| **HTTP** | The language of the web: requests go out, responses come back. | The order slip format. |
| **Endpoint** | One address an API answers at: `/predict`. | One counter in the restaurant. |
| **GET / POST** | Ask for something / send something to be processed. | "What's today's special?" / "Here's my order." |
| **Status code** | A number saying how it went: 200 OK, 422 bad input, 500 server broke. | "Coming right up" / "We don't serve that". |
| **Latency** | How long one request takes. | Time from order to food. |

## Sections at a glance

| # | Section | Time |
|---|---|---|
| 01 | [Save it: models and model cards](#01--save-it-models-and-model-cards) | ~10 min |
| 02 | [HTTP and APIs in ten minutes](#02--http-and-apis-in-ten-minutes) | ~10 min |
| 03 | [Your first API with FastAPI](#03--your-first-api-with-fastapi) | ~12 min |
| 04 | [Build it: train, serve and call the fraud API](#04--build-it-train-serve-and-call-the-fraud-api) | ~30 min |

---

## 01 · Save it: models and model cards

```bash
python3 chapter-13-serve-the-model/stage-1-local/01_save_and_load.py
```

```python
import joblib
joblib.dump(model, "tiny_model.joblib")        # model -> file (serialize)
loaded = joblib.load("tiny_model.joblib")      # file -> model, ready to predict
```

**You should see** `[0 1]` and a number close to `1.0`. Training can take hours; loading takes
milliseconds. **Train once, serve many.**

A model file alone is a mystery box. So we save a **model card** next to it: a JSON file with
what kind of model it is, which features it expects, what data it learned from, and its scores.
Six months from now, when someone asks *"which model is running and how good is it?"*, the card answers.

> ⚠️ **Security:** a `.joblib` (or `.pkl`) file can run code when loaded. Only load model files
> that you or your team made. Never one downloaded from a stranger.

## 02 · HTTP and APIs in ten minutes

Every time you open a web page, your browser sends an **HTTP request** and gets a **response**.
APIs use the same thing, but send JSON instead of web pages.

```text
POST http://127.0.0.1:8000/predict            <- method + address (URL)
Content-Type: application/json
{"amount": 909.98, "merchant": "electronics", "hour": 1}     <- the body: JSON (Chapter 05!)

200 OK                                        <- status code
{"fraud_probability": 0.933, "flagged": true, ...}           <- the response body
```

| Part | Meaning |
|---|---|
| `127.0.0.1` | "This computer" (also called `localhost`). |
| `:8000` | The **port**: which program on the computer to talk to. |
| `/predict` | The **endpoint**. |
| `GET` / `POST` | Ask for something / send data to be processed. |
| `200` / `422` / `500` | OK / you sent bad input / the server broke. |

## 03 · Your first API with FastAPI

```bash
python3 chapter-13-serve-the-model/stage-1-local/02_hello_api.py
```

```python
from fastapi import FastAPI
app = FastAPI()

@app.get("/hello")                        # when someone visits /hello...
def hello(name: str = "world"):           # ...run this
    return {"message": f"Hello, {name}!"} # a dict goes back as JSON
```

While it's running, open these in your browser:

- <http://127.0.0.1:8001/hello?name=Ada> → `{"message":"Hello, Ada!"}`
- <http://127.0.0.1:8001/docs> → a full, clickable API page that FastAPI **wrote for you**, from your type hints.

Press `Ctrl + C` in the terminal to stop it. A **server** runs until you stop it: that's normal.

The `@app.get(...)` line is a **decorator** (like `@dataclass` in Chapter 11): it registers the
function as the handler for that address. **FastAPI reads your type hints** (`name: str`) to
check input and write the docs. Chapter 11's type hints, paying off.

---

## 04 · Build it: train, serve and call the fraud API

### Step 1 · Train, gate and save the model

```bash
python3 -m fraudkit train
```

**You should see** log lines (loaded, cleaned, trained, quality gate passed, saved), then:

```json
{
  "model_version": "1.0.0+37312bb5",
  "metrics": {
    "always_not_fraud": { "accuracy": 0.973, "precision": 0.0, "recall": 0.0, "f1": 0.0 },
    "hand_rules":       { "accuracy": 0.934, "precision": 0.243, "recall": 0.667, "f1": 0.356 },
    "random_forest":    { "accuracy": 0.921, "precision": 0.242, "recall": 0.889, "f1": 0.381 }
  }
}
saved -> artifacts/model.joblib and model_card.json
```

(Your log times will differ; everything else should match.) **Same F1 as Chapter 09: 0.381.**
Same data, same settings, same split → same model. That's reproducibility, all the way from Chapter 07.

Open `artifacts/model_card.json`. Find the `model_version`: `1.0.0` is fraudkit's version and
`37312bb5` is a **fingerprint of the exact data file**. Change one byte of the CSV and the
fingerprint changes. You can always tell which data a model came from. The code is in
[`fraudkit/model.py`](../fraudkit/model.py) and [`fraudkit/pipeline.py`](../fraudkit/pipeline.py).

### Step 2 · Score one payment from the command line

```bash
python3 -m fraudkit predict --amount 909.98 --merchant electronics --hour 1 --txn-id T00098
python3 -m fraudkit predict --amount 52.12 --merchant grocery --hour 10
```

**You should see** `"fraud_probability": 0.933, "flagged": true` for the first, and `0.013, false`
for the second. The model gives a **probability**; the **threshold** (0.5, from
`FRAUDKIT_THRESHOLD`) turns it into yes/no. Chapter 06's threshold, now on a real model.

### Step 3 · Start the service

```bash
python3 -m fraudkit serve
```

**You should see:** `fraudkit API on http://127.0.0.1:8000  (docs: /docs · stop: Ctrl + C)`.
Leave this terminal running. Open <http://127.0.0.1:8000/docs>, click **POST /predict → Try it
out**, and send a payment.

Read [`fraudkit/api.py`](../fraudkit/api.py). It's short:

| Piece | Why it's there |
|---|---|
| `class PaymentIn(BaseModel)` with `Field(gt=0)`, `Literal[MERCHANTS]`, `Field(ge=0, le=23)` | **Validation at the door.** Bad input gets a clear `422` before it reaches the model. |
| `load_model(...)` inside `create_app`, **not** inside `predict` | Load once at start-up. Loading per request would make every call slow. |
| `GET /health` | Lets other systems check the service is alive, and which model it runs. |
| `latency_ms` in every answer, and a log line per request | You can't improve speed you don't measure. |
| `response_model=PredictionOut` | The answer's shape is a promise; FastAPI enforces it. |

### Step 4 · Call it like another team would

Open a **second** terminal (leave the server running), `cd python-for-ai-ml`, activate the box, then:

**From Python** (standard library only, so any team could run it):

```bash
python3 chapter-13-serve-the-model/stage-1-local/03_call_the_api.py
```

**From the terminal** (Mac/Linux):

```bash
curl -s http://127.0.0.1:8000/health
curl -s -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" \
     -d '{"txn_id": "T00098", "amount": 909.98, "merchant": "electronics", "hour": 1}'
```

**From PowerShell:**

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/predict -ContentType "application/json" `
  -Body '{"txn_id": "T00098", "amount": 909.98, "merchant": "electronics", "hour": 1}'
```

**You should see** `{"txn_id":"T00098","fraud_probability":0.933,"flagged":true,"model_version":"1.0.0+37312bb5","latency_ms":...}`,
and in the **first** terminal, a log line for that request.

### Step 5 · Send it garbage

```bash
curl -s -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" \
     -d '{"amount": -5, "merchant": "casino", "hour": 30}'
```

**You should see** a `422` answer listing **all three** problems: amount must be greater than 0,
merchant must be one of the five, hour must be at most 23. The model never saw it. Stop the
server with `Ctrl + C` when you're done.

### Check it (Stage 2)

```bash
python3 check.py 13
```

The check trains a model in a temporary folder, tests the card, the `predict` command, and the
API (using FastAPI's `TestClient`, which calls your app **in memory**, no server needed).

---

## Break it on purpose

1. Stop the server, then run `03_call_the_api.py` again.
2. Run `FRAUDKIT_ARTIFACTS=empty_folder python3 -m fraudkit predict --amount 5 --merchant fuel --hour 1`.

<details><summary>What you'll see</summary>

1. `error: the API is not running. In another terminal run: python3 -m fraudkit serve`. The client catches the connection error and says what to do.
2. `error: no model in empty_folder/. Train one first: python3 -m fraudkit train`. A missing model is a clear sentence, not a Traceback.
</details>

## Your turn (10 minutes)

Add a `GET /model` endpoint to `fraudkit/api.py` that returns the whole model card. (Hint: copy
the shape of `health()`, and `return card`.) Restart the server and open <http://127.0.0.1:8000/model>.

## Self-check, from memory

**"Why is the model loaded once at start-up, not on every request? And what status code does bad input get?"**

<details><summary>Check yourself</summary>

Loading is slow and the model doesn't change between requests, so loading it per request would make every call slow for no reason. Bad input gets `422`, with a message saying which field was wrong, and the model never sees it.
</details>

## Recap · your win

- ✅ **Save and load** models with joblib, plus a **model card** with a data fingerprint.
- ✅ **HTTP**: methods, endpoints, JSON bodies, status codes.
- ✅ **FastAPI**: decorators, type hints → validation and docs for free.
- ✅ **You served a real model**, called it three ways, and watched it refuse bad input.

## Where this shows up in real AI systems

This **is** how models are served in production: a container runs an app like `fraudkit/api.py`,
a load balancer sends it thousands of requests a second, `/health` is checked every few seconds,
and logs and latency go to a dashboard. Model registries are giant shelves of model cards.
You've built the smallest honest version of all of it.

**Next · [Chapter 14: Ship the System](../chapter-14-ship-the-system/README.md).**
One command that trains, gates, smoke-tests and checks for drift, and refuses to ship anything that isn't good enough.

---

## Appendix A · Exercises

**01 · A stricter service.** Start the server with `FRAUDKIT_THRESHOLD=0.3`. Is a $120 online payment at 10 p.m. flagged now? What about with 0.7?

<details><summary>Solution</summary>

`FRAUDKIT_THRESHOLD=0.3 python3 -m fraudkit serve`, then post `{"amount": 120, "merchant": "online", "hour": 22}`. The probability stays the same; only the yes/no cut-off moves. Same model, different business decision.
</details>

**02 · Batch endpoint.** Add `POST /predict_batch` that takes a **list** of payments and returns a list of answers.

<details><summary>Solution</summary>

```python
@app.post("/predict_batch")
def predict_batch(payments: list[PaymentIn]) -> list[dict]:
    return [predict_one(model, Transaction(**p.model_dump()), settings.threshold) for p in payments]
```
</details>

**03 · Timeouts.** In `03_call_the_api.py`, change `timeout=5.0` to `timeout=0.000001`. What happens? Why should every network call have a timeout?

<details><summary>Solution</summary>

It fails with a timeout error almost at once. Without a timeout, a client waits **forever** on a stuck server, and a stuck client can freeze a whole system. Always set one.
</details>

**04 · Read the card.** Write a 5-line Python script that loads `artifacts/model_card.json` and prints the model version, the training rows and the random forest's recall.

<details><summary>Solution</summary>

```python
import json
card = json.load(open("artifacts/model_card.json"))
print(card["model_version"])
print(card["train_rows"])
print(card["metrics"]["random_forest"]["recall"])
```
</details>

## Appendix B · Glossary: every term from Chapter 13

| Term | Meaning |
|---|---|
| **joblib** | Saves and loads Python objects (like models) to files. |
| **Serialize** | Turn an in-memory object into a file (and back: deserialize). |
| **Model card** | JSON describing a model: type, features, data, scores, version. |
| **Data fingerprint** | A short hash of the exact data file a model learned from. |
| **API / endpoint** | A program's order counter / one address on it. |
| **HTTP, GET, POST** | The web's request/response language and its two main verbs. |
| **Status code** | 200 OK · 422 invalid input · 500 server error. |
| **localhost / 127.0.0.1** | "This computer". |
| **Port** | Which program on the computer to talk to (`:8000`). |
| **FastAPI** | A Python framework that turns functions into API endpoints. |
| **uvicorn** | The server program that runs a FastAPI app. |
| **pydantic / BaseModel** | Classes that validate incoming data using type hints. |
| **Health check** | An endpoint that says "I'm alive". |
| **Latency** | Time taken by one request. |
| **Timeout** | The longest a client will wait before giving up. |
