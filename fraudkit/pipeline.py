"""The whole system in one place (Chapters 13-14).

train():  load -> check -> clean -> split -> train -> score -> GATE -> save
ship():   train() -> smoke-test the API -> drift check -> write a report

The QUALITY GATE is the most important line in this file. A model that
does not beat (1) the do-nothing model and (2) our own hand-written rules
is not shipped, no matter how good its accuracy looks.
"""
from __future__ import annotations

import json
import logging
from pathlib import Path

from fraudkit.config import Settings
from fraudkit.data import clean, fingerprint, load_transactions, summarize
from fraudkit.errors import QualityGateError
from fraudkit.model import evaluate, make_card, save_model, split, train_model
from fraudkit.monitor import drift_report

log = logging.getLogger(__name__)


def quality_gate(metrics: dict, min_f1: float) -> list[str]:
    """Return the list of reasons to REFUSE this model (empty list = ship it)."""
    f1 = metrics["random_forest"]["f1"]
    problems = []
    if f1 <= metrics["always_not_fraud"]["f1"]:
        problems.append(f"F1 {f1} does not beat the do-nothing model")
    if f1 <= metrics["hand_rules"]["f1"]:
        problems.append(f"F1 {f1} does not beat the hand-written rules ({metrics['hand_rules']['f1']})")
    if f1 < min_f1:
        problems.append(f"F1 {f1} is below the minimum {min_f1}")
    return problems


def train(settings: Settings) -> dict:
    raw = load_transactions(settings.data_path)
    data = clean(raw)
    s = split(data, settings.seed)
    model = train_model(s.X_train, s.y_train, settings.seed)
    metrics = evaluate(model, s, settings.threshold)

    problems = quality_gate(metrics, settings.min_f1)
    if problems:
        raise QualityGateError("model NOT saved: " + "; ".join(problems))
    log.info("quality gate passed")

    card = make_card(metrics, s, fingerprint(settings.data_path), settings.threshold)
    save_model(model, card, settings.artifacts_dir)
    return {"summary": summarize(raw), "card": card, "clean_data": data, "test_rows": s.test_rows}


def smoke_test(settings: Settings) -> dict:
    """Start the API in memory and send it two real requests, like a first customer would."""
    from fastapi.testclient import TestClient

    from fraudkit.api import create_app

    client = TestClient(create_app(settings))
    health = client.get("/health").json()
    risky = client.post("/predict", json={"txn_id": "T00098", "amount": 909.98,
                                          "merchant": "electronics", "hour": 1}).json()
    calm = client.post("/predict", json={"txn_id": "T00003", "amount": 52.12,
                                         "merchant": "grocery", "hour": 10}).json()
    bad = client.post("/predict", json={"amount": -5, "merchant": "casino", "hour": 30})
    return {
        "health": health["status"],
        "risky_payment_flagged": risky["flagged"],
        "calm_payment_flagged": calm["flagged"],
        "bad_input_rejected": bad.status_code == 422,
        "ok": health["status"] == "ok" and risky["flagged"] and not calm["flagged"] and bad.status_code == 422,
    }


def ship(settings: Settings) -> dict:
    trained = train(settings)
    smoke = smoke_test(settings)
    # Reference = the rows the model learned from. Current = rows it never saw (a stand-in for "tomorrow").
    reference = trained["clean_data"].drop(index=trained["test_rows"].index)
    drift = drift_report(reference, trained["test_rows"])

    report = {
        "model_version": trained["card"]["model_version"],
        "data": trained["summary"],
        "metrics": trained["card"]["metrics"],
        "smoke_test": smoke,
        "drift": drift,
        "shipped": smoke["ok"] and not drift["drift_detected"],
    }
    path = Path(settings.artifacts_dir) / "ship_report.json"
    path.write_text(json.dumps(report, indent=2) + "\n")
    log.info("wrote %s", path)
    return report
