# Lesson 3 · JSON: how programs send dicts and lists to each other.
# Web APIs, AI services and config files all speak JSON. It looks almost exactly like a dict.
#
#     python3 chapter-05-dictionaries-and-json/stage-1-local/03_json.py
import json   # import = bring in a tool that comes with Python

txn = {"txn_id": "T00004", "amount": 415.22, "flagged": True, "notes": None}

text = json.dumps(txn)          # dict -> JSON text (dumps = "dump to string")
print(text)                     # note: True -> true, None -> null
print(type(text))               # <class 'str'>

back = json.loads(text)         # JSON text -> dict (loads = "load from string")
print(back["amount"] + 1)       # 416.22

print(json.dumps(txn, indent=2))   # pretty, for humans
