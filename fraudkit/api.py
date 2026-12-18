"""Serve the model over HTTP with FastAPI (Chapter 13).

An API turns your model into a service: any program, in any language,
can send a payment as JSON and get an answer back as JSON.

    GET  /health    is the service up, and which model is it running?
    POST /predict   score one payment

Start it:   python3 -m fraudkit serve
Then open:  http://127.0.0.1:8000/docs   (FastAPI writes this page for you)
"""
from __future__ import annotations

import logging
import time
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from fraudkit import __version__
from fraudkit.config import Settings
from fraudkit.errors import FraudkitError
from fraudkit.model import load_model, predict_one
from fraudkit.schema import MERCHANTS, Transaction

log = logging.getLogger(__name__)


class PaymentIn(BaseModel):
    """What a caller must send. FastAPI rejects anything else with a clear 422 error."""
    amount: float = Field(gt=0, le=1_000_000, examples=[909.98])
    merchant: Literal[MERCHANTS]
    hour: int = Field(ge=0, le=23, examples=[1])
    txn_id: str = Field(default="", max_length=64, examples=["T00098"])


class PredictionOut(BaseModel):
    txn_id: str
    fraud_probability: float
    flagged: bool
    model_version: str
    latency_ms: float


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build the app. Loading the model HERE (once) keeps every request fast."""
    settings = settings or Settings.from_env()
    model, card = load_model(settings.artifacts_dir)
    app = FastAPI(title="fraudkit", version=__version__,
                  description="Scores card payments for fraud. Built in Python for AI/ML, Chapter 13.")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "model_version": card["model_version"], "threshold": settings.threshold}

    @app.post("/predict", response_model=PredictionOut)
    def predict(payment: PaymentIn) -> PredictionOut:
        start = time.perf_counter()
        try:
            result = predict_one(model, Transaction(**payment.model_dump()), settings.threshold)
        except FraudkitError as err:
            raise HTTPException(status_code=422, detail=str(err)) from err
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        log.info("predict txn=%s p=%.3f flagged=%s %.1fms", result["txn_id"] or "-",
                 result["fraud_probability"], result["flagged"], latency_ms)
        return PredictionOut(**result, model_version=card["model_version"], latency_ms=latency_ms)

    return app
