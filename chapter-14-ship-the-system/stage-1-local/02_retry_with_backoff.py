# Lesson 2 · Networks fail. Retry a FEW times, waiting longer each time, then give up loudly.
#
#     python3 chapter-14-ship-the-system/stage-1-local/02_retry_with_backoff.py
import random
import time


class TemporaryError(Exception):
    """A problem that might fix itself (busy server, dropped connection)."""


def flaky_service(rng: random.Random) -> str:
    if rng.random() < 0.6:                          # fails 60% of the time
        raise TemporaryError("service busy")
    return "scored!"


def call_with_retry(fn, attempts: int = 4, base_wait: float = 0.1):
    for attempt in range(1, attempts + 1):
        try:
            return fn()
        except TemporaryError as err:
            if attempt == attempts:
                raise RuntimeError(f"gave up after {attempts} attempts: {err}") from err
            wait = base_wait * 2 ** (attempt - 1)   # 0.1s, 0.2s, 0.4s ... ("exponential backoff")
            print(f"attempt {attempt} failed ({err}); waiting {wait:.1f}s")
            time.sleep(wait)


rng = random.Random(7)                              # fixed seed: same story every run
print(call_with_retry(lambda: flaky_service(rng)))
# Never retry errors that can't fix themselves (a wrong password, bad input). Fail at once.
