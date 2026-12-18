"""Settings, read from environment variables (Chapter 12).

Code is the same everywhere. Settings change per place (your laptop, a test,
a server). So settings live OUTSIDE the code, in environment variables,
with safe defaults. Secrets such as API keys always work this way.

    FRAUDKIT_DATA         the CSV to train on        (default data/transactions.csv)
    FRAUDKIT_ARTIFACTS    where models are saved     (default artifacts)
    FRAUDKIT_THRESHOLD    probability that flags     (default 0.5)
    FRAUDKIT_MIN_F1       the quality bar to ship    (default 0.30)
    FRAUDKIT_LOG_LEVEL    DEBUG, INFO, WARNING ...   (default INFO)
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from fraudkit.errors import FraudkitError


@dataclass(frozen=True)
class Settings:
    data_path: Path = Path("data/transactions.csv")
    artifacts_dir: Path = Path("artifacts")
    threshold: float = 0.5
    min_f1: float = 0.30
    log_level: str = "INFO"
    seed: int = 42

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None) -> Settings:
        """Read settings from the environment. Pass a dict instead to test it."""
        env = os.environ if env is None else env
        try:
            s = cls(
                data_path=Path(env.get("FRAUDKIT_DATA", cls.data_path)),
                artifacts_dir=Path(env.get("FRAUDKIT_ARTIFACTS", cls.artifacts_dir)),
                threshold=float(env.get("FRAUDKIT_THRESHOLD", cls.threshold)),
                min_f1=float(env.get("FRAUDKIT_MIN_F1", cls.min_f1)),
                log_level=env.get("FRAUDKIT_LOG_LEVEL", cls.log_level).upper(),
            )
        except ValueError as err:
            raise FraudkitError(f"bad setting in environment: {err}") from err
        if not 0 < s.threshold < 1:
            raise FraudkitError(f"FRAUDKIT_THRESHOLD must be between 0 and 1, got {s.threshold}")
        return s
