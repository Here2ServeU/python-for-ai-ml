# Lesson 1 · logging: print() for the person, logs for the system.
#
#     python3 chapter-12-code-that-stays-working/stage-1-local/01_logging.py
import logging

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)-7s %(name)s: %(message)s")
log = logging.getLogger("payments")

log.debug("tiny detail, hidden unless the level is DEBUG")
log.info("loaded %d rows", 5000)                  # normal events
log.warning("%d rows have a blank amount", 83)    # something to look at
log.error("could not reach the AI service")       # something failed

# Change level=logging.INFO to level=logging.DEBUG above and run again: the debug line appears.
