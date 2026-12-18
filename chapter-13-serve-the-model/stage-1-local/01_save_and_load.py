# Lesson 1 · Save a trained model to a file, then load it back.
# Training can take hours. Saving means you train ONCE and serve many times.
#
#     python3 chapter-13-serve-the-model/stage-1-local/01_save_and_load.py
import json

import joblib
from sklearn.linear_model import LogisticRegression

# A tiny model: learn "big amount -> fraud" from six examples.
X = [[20], [35], [50], [700], [850], [990]]
y = [0, 0, 0, 1, 1, 1]
model = LogisticRegression().fit(X, y)

joblib.dump(model, "tiny_model.joblib")                       # model -> file
card = {"name": "tiny", "features": ["amount"], "trained_on_rows": len(X)}
with open("tiny_model_card.json", "w") as f:
    json.dump(card, f, indent=2)                              # what it IS, in plain JSON

loaded = joblib.load("tiny_model.joblib")                     # file -> model
print(loaded.predict([[30], [900]]))                          # [0 1]
print(round(loaded.predict_proba([[900]])[0][1], 3))          # how sure: close to 1.0
# Safety: joblib files can run code when loaded. Only load models you or your team made.
