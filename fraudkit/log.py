"""One place to set up logging (Chapter 12).

print() is for the person running a command. logging is for the people who
run the SYSTEM: every line gets a time, a level and the module it came from,
and you can turn the detail up (DEBUG) or down (WARNING) without editing code.
Logs go to stderr, so they never get mixed into a command's real output.
"""
import logging
import sys


def setup_logging(level: str = "INFO") -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s %(levelname)-7s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
        stream=sys.stderr,
        force=True,
    )
