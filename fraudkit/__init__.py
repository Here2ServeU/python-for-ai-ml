"""fraudkit: the course's fraud-detection system, built in Chapters 11-14.

Each module (file) does ONE job:

    errors.py    our own error types                  (Chapter 11)
    schema.py    what a valid transaction looks like  (Chapter 11)
    data.py      load, check and clean the CSV        (Chapter 11)
    features.py  turn rows into numbers for a model   (Chapter 11)
    rules.py     the hand-written rules, as a class   (Chapter 11)
    config.py    settings from environment variables  (Chapter 12)
    log.py       one place to set up logging          (Chapter 12)
    model.py     train, score, save and load a model  (Chapter 13)
    api.py       serve the model over HTTP            (Chapter 13)
    monitor.py   notice when new data looks different (Chapter 14)
    pipeline.py  the whole system, one command        (Chapter 14)
    __main__.py  the command line: python3 -m fraudkit ...

Run `python3 -m fraudkit --help` from the repo root to see every command.
"""

__version__ = "1.0.0"
