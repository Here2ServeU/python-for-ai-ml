# Lesson 3 · How fast is the service? Measure it; don't guess.
# Sends 200 requests to the API (in memory, no server needed) and reports p50 and p95.
#   p50: half of requests were faster than this.   p95: 95 in 100 were faster than this.
# Users feel the slow ones, so engineers watch p95, not the average.
#
#     python3 -m fraudkit train          # once, so there is a model to serve
#     python3 chapter-14-ship-the-system/stage-1-local/03_measure_latency.py
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from fastapi.testclient import TestClient   # noqa: E402

from fraudkit.api import create_app        # noqa: E402

client = TestClient(create_app())
payment = {"amount": 120.0, "merchant": "online", "hour": 22}

timings_ms = []
for _ in range(200):
    start = time.perf_counter()
    client.post("/predict", json=payment).raise_for_status()
    timings_ms.append((time.perf_counter() - start) * 1000)

q = statistics.quantiles(timings_ms, n=100)
print(f"requests: {len(timings_ms)}")
print(f"p50: {q[49]:.1f} ms   p95: {q[94]:.1f} ms   slowest: {max(timings_ms):.1f} ms")
