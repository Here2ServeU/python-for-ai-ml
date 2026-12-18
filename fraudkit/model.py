"""Train, score, save and load the fraud model (Chapter 13).

The model is the same random forest as Chapter 09, so you can check it
gets the same F1 (0.381). What is new is everything AROUND the model that
a real system needs: a saved file, a "model card" that says exactly what
it is and how good it is, and one function that scores a single payment.
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from fraudkit import __version__
from fraudkit.errors import FraudkitError
from fraudkit.features import FEATURE_COLUMNS, build_features
from fraudkit.rules import RuleBasedDetector
from fraudkit.schema import Transaction

log = logging.getLogger(__name__)

MODEL_FILE = "model.joblib"
CARD_FILE = "model_card.json"


@dataclass
class Split:
    """The four pieces of a train/test split, plus the raw test rows (for the rules)."""
    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series
    test_rows: pd.DataFrame


def split(clean_df: pd.DataFrame, seed: int = 42) -> Split:
    """Hide 20% as the final quiz, BEFORE any training (same as Chapter 09)."""
    X = build_features(clean_df)
    y = clean_df["is_fraud"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=seed, stratify=y)
    return Split(X_tr, X_te, y_tr, y_te, clean_df.loc[X_te.index])


def train_model(X_train: pd.DataFrame, y_train: pd.Series, seed: int = 42) -> RandomForestClassifier:
    model = RandomForestClassifier(n_estimators=67, max_depth=6, min_samples_leaf=5,
                                   class_weight="balanced", random_state=seed)
    model.fit(X_train, y_train)
    log.info("trained random forest on %d rows", len(X_train))
    return model


def score(y_true, y_pred) -> dict:
    return {
        "accuracy": round(accuracy_score(y_true, y_pred), 3),
        "precision": round(precision_score(y_true, y_pred, zero_division=0), 3),
        "recall": round(recall_score(y_true, y_pred, zero_division=0), 3),
        "f1": round(f1_score(y_true, y_pred, zero_division=0), 3),
    }


def fraud_probability(model, X: pd.DataFrame):
    """Column 1 of predict_proba is 'how likely is this fraud?' (0.0 to 1.0)."""
    return model.predict_proba(X)[:, 1]


def evaluate(model, s: Split, threshold: float = 0.5) -> dict:
    """Score the model AND the two things it must beat, on the same hidden quiz."""
    flagged = (fraud_probability(model, s.X_test) >= threshold).astype(int)
    return {
        "always_not_fraud": score(s.y_test, [0] * len(s.y_test)),
        "hand_rules": score(s.y_test, RuleBasedDetector().predict(s.test_rows)),
        "random_forest": score(s.y_test, flagged),
    }


def save_model(model, card: dict, directory: str | Path) -> Path:
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, directory / MODEL_FILE)
    (directory / CARD_FILE).write_text(json.dumps(card, indent=2) + "\n")
    log.info("saved model and card to %s", directory)
    return directory


def load_model(directory: str | Path):
    """Load a model WE saved. Never load a .joblib file from a stranger: it can run code."""
    directory = Path(directory)
    if not (directory / MODEL_FILE).exists():
        raise FraudkitError(f"no model in {directory}/. Train one first: python3 -m fraudkit train")
    card = json.loads((directory / CARD_FILE).read_text())
    if card.get("features") != FEATURE_COLUMNS:
        raise FraudkitError("the saved model expects different features. Retrain it: python3 -m fraudkit train")
    return joblib.load(directory / MODEL_FILE), card


def make_card(metrics: dict, s: Split, data_fp: str, threshold: float) -> dict:
    """A model card: what this model is, what it was trained on, and how good it is."""
    return {
        "model_version": f"{__version__}+{data_fp[:8]}",
        "model_type": "RandomForestClassifier",
        "fraudkit_version": __version__,
        "scikit_learn_version": sklearn.__version__,
        "data_fingerprint": data_fp,
        "train_rows": len(s.X_train),
        "test_rows": len(s.X_test),
        "features": FEATURE_COLUMNS,
        "threshold": threshold,
        "metrics": metrics,
    }


def predict_one(model, txn: Transaction, threshold: float = 0.5) -> dict:
    """Score ONE live payment. This is what the API calls for every request."""
    if txn.amount is None:
        raise FraudkitError("amount is required to score a payment")
    X = build_features(pd.DataFrame([txn.to_dict()]))
    p = float(fraud_probability(model, X)[0])
    return {"txn_id": txn.txn_id, "fraud_probability": round(p, 3), "flagged": p >= threshold}
