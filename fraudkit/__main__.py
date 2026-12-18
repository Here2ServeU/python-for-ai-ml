"""The fraudkit command line. Run from the repo root, inside your .venv box:

    python3 -m fraudkit inspect                 # check the data (Chapter 11)
    python3 -m fraudkit rules                   # score the hand-written rules (Chapter 11)
    python3 -m fraudkit train                   # train, gate and save a model (Chapter 13)
    python3 -m fraudkit predict --amount 909.98 --merchant electronics --hour 1
    python3 -m fraudkit serve                   # start the web API (Chapter 13)
    python3 -m fraudkit ship                    # the whole system, end to end (Chapter 14)

`python3 -m fraudkit` runs THIS file. Python looks for a folder called
fraudkit in the current folder, which is why you run it from the repo root.
"""
from __future__ import annotations

import argparse
import json
import logging
import sys

from fraudkit import __version__
from fraudkit.config import Settings
from fraudkit.errors import FraudkitError
from fraudkit.log import setup_logging

log = logging.getLogger("fraudkit")


def show(obj: dict) -> None:
    print(json.dumps(obj, indent=2))


def cmd_inspect(settings: Settings, args) -> None:
    from fraudkit.data import load_transactions, summarize
    show(summarize(load_transactions(settings.data_path)))


def cmd_rules(settings: Settings, args) -> None:
    from fraudkit.data import clean, load_transactions
    from fraudkit.model import score
    from fraudkit.rules import RuleBasedDetector

    df = clean(load_transactions(settings.data_path))
    detector = RuleBasedDetector(threshold=args.threshold)
    print(detector)
    show(score(df["is_fraud"], detector.predict(df)))


def cmd_train(settings: Settings, args) -> None:
    from fraudkit.pipeline import train
    card = train(settings)["card"]
    show({"model_version": card["model_version"], "metrics": card["metrics"]})
    print(f"saved -> {settings.artifacts_dir}/model.joblib and model_card.json")


def cmd_predict(settings: Settings, args) -> None:
    from fraudkit.model import load_model, predict_one
    from fraudkit.schema import Transaction

    model, card = load_model(settings.artifacts_dir)
    txn = Transaction(amount=args.amount, merchant=args.merchant, hour=args.hour, txn_id=args.txn_id)
    show({**predict_one(model, txn, settings.threshold), "model_version": card["model_version"]})


def cmd_serve(settings: Settings, args) -> None:
    import uvicorn

    from fraudkit.api import create_app
    print(f"fraudkit API on http://{args.host}:{args.port}  (docs: /docs · stop: Ctrl + C)")
    uvicorn.run(create_app(settings), host=args.host, port=args.port, log_level="warning")


def cmd_ship(settings: Settings, args) -> None:
    from fraudkit.pipeline import ship
    report = ship(settings)
    show({k: report[k] for k in ("model_version", "smoke_test", "shipped")})
    print(f"drift detected: {report['drift']['drift_detected']}")
    print(f"full report -> {settings.artifacts_dir}/ship_report.json")
    if not report["shipped"]:
        sys.exit("error: NOT shipped. Read ship_report.json to see which check failed.")


def build_parser() -> argparse.ArgumentParser:
    # --log-level works before OR after the command, so both of these are fine:
    #   python3 -m fraudkit --log-level DEBUG train      python3 -m fraudkit train --log-level DEBUG
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--log-level", default=argparse.SUPPRESS,
                        help="DEBUG, INFO, WARNING (overrides FRAUDKIT_LOG_LEVEL)")

    parser = argparse.ArgumentParser(prog="python3 -m fraudkit", parents=[common],
                                     description="The course's fraud-detection system.")
    parser.add_argument("--version", action="version", version=f"fraudkit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")
    _add = sub.add_parser
    sub.add_parser = lambda *a, **kw: _add(*a, parents=[common], **kw)   # every command gets --log-level

    sub.add_parser("inspect", help="check the data and print a summary").set_defaults(func=cmd_inspect)

    p = sub.add_parser("rules", help="score the hand-written rules on all the data")
    p.add_argument("--threshold", type=int, default=2, help="warning signs needed to flag (1-3)")
    p.set_defaults(func=cmd_rules)

    sub.add_parser("train", help="train, quality-gate and save a model").set_defaults(func=cmd_train)

    p = sub.add_parser("predict", help="score one payment with the saved model")
    p.add_argument("--amount", type=float, required=True)
    p.add_argument("--merchant", required=True)
    p.add_argument("--hour", type=int, required=True)
    p.add_argument("--txn-id", default="")
    p.set_defaults(func=cmd_predict)

    p = sub.add_parser("serve", help="start the web API")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8000)
    p.set_defaults(func=cmd_serve)

    sub.add_parser("ship", help="train, smoke-test, drift-check and report").set_defaults(func=cmd_ship)
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    try:
        settings = Settings.from_env()
        setup_logging(getattr(args, "log_level", None) or settings.log_level)
        args.func(settings, args)
    except FraudkitError as err:
        sys.exit(f"error: {err}")
    except ModuleNotFoundError as err:
        sys.exit(f"error: {err}. Are you inside your .venv box? Run: pip install -r requirements.txt")


if __name__ == "__main__":
    main()
