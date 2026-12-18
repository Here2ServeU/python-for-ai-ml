# Lesson 3 · Call the fraud API from Python, like another team's program would.
# Start the API first in a SECOND terminal:   python3 -m fraudkit serve
# Then run this:   python3 chapter-13-serve-the-model/stage-1-local/03_call_the_api.py
import json
import sys
import urllib.error
import urllib.request

URL = "http://127.0.0.1:8000"


def post_json(path: str, payload: dict, timeout: float = 5.0) -> dict:
    """Send JSON, get JSON back. Always set a timeout: a stuck call should not hang forever."""
    req = urllib.request.Request(URL + path, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


try:
    print(post_json("/predict", {"txn_id": "T00098", "amount": 909.98, "merchant": "electronics", "hour": 1}))
    print(post_json("/predict", {"txn_id": "T00003", "amount": 52.12, "merchant": "grocery", "hour": 10}))
except urllib.error.URLError:
    sys.exit("error: the API is not running. In another terminal run: python3 -m fraudkit serve")
