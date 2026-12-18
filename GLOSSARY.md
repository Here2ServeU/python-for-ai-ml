# Glossary

Every new word in this course, in plain English. The chapter number says where it's taught.

## The core words, A to Z

| Word | Plain words | Ch |
|---|---|:-:|
| **API** | A way for one program to ask another for something, usually over HTTP with JSON. | 10 |
| **Argument / parameter** | The value you pass into a function / the input name in its definition. | 06 |
| **Array** | NumPy's fast list of same-type numbers. | 08 |
| **assert** | Stop with an error if a claim is false. A one-line test. | 06 |
| **Baseline** | A simple thing a model must beat: the do-nothing model, or hand-written rules. | 09 |
| **bool** | `True` or `False`. | 02 |
| **Class / object** | A blueprint / one thing built from it. | 11 |
| **Comprehension** | A one-line loop that builds a list: `[x for x in xs if ...]`. | 04 |
| **Confusion matrix** | The four counts of a yes/no detector: caught, missed, false alarms, correctly left alone. | 09 |
| **CSV** | A spreadsheet saved as plain text, commas between columns. | 07 |
| **Dataclass** | A class for records; can validate itself in `__post_init__`. | 11 |
| **DataFrame** | A pandas table. | 08 |
| **dict** | Values stored under labels: `{"amount": 415.22}`. | 05 |
| **Drift** | New data that no longer looks like the training data. | 14 |
| **Environment variable** | A setting passed in from outside the program. Where keys and config live. | 10 |
| **Exception** | An error raised while a program runs. Catch it with `try` / `except`. | 07 |
| **f-string** | `f"...{value}..."`: text with values slotted in. | 02 |
| **F1 score** | One score that needs both precision and recall to be good. 0 to 1. | 09 |
| **False alarm (false positive)** | Flagging something that was fine. | 03 |
| **FastAPI** | A Python framework that turns functions into web API endpoints. | 13 |
| **Feature / label** | What a model looks at (X) / what it must predict (y). | 09 |
| **float / int** | Decimal number / whole number. | 02 |
| **for loop** | Run the same steps for every item. | 04 |
| **Function** | A named, reusable block of code: `def name(...):`. | 06 |
| **JSON** | The text format programs use to send dicts and lists. | 05 |
| **list** | Values in order, counted from 0: `[1, 2, 3]`. | 04 |
| **LLM** | Large Language Model: an AI that reads and writes text, like Claude. | 10 |
| **Logging** | Timestamped, levelled messages for the people running a system. | 12 |
| **Model** | Rules a computer learned from examples. | 09 |
| **Model card** | A JSON file saying what a model is, what it learned from, and how good it is. | 13 |
| **Module / package** | One `.py` file / a folder of them with `__init__.py`. | 11 |
| **None** | Python's "nothing here": a blank value. Not zero. | 02 |
| **pandas / NumPy** | The Python packages for tables / fast number arrays. | 08 |
| **pip** | The tool that installs packages. | 07 |
| **Precision / recall** | When it says fraud, is it right? / Of all fraud, how much did it catch? | 09 |
| **Quality gate** | An automatic pass/stop check before a model is shipped. | 14 |
| **Repo root** | The top `python-for-ai-ml` folder. Run every command from here. | 01 |
| **requirements.txt** | The list of every package and its exact version. | 07 |
| **Smoke test** | A few quick real requests to check a new service basically works. | 14 |
| **str (string)** | Text, in quotes. | 02 |
| **Terminal** | A window where you type commands. | 01 |
| **Test / unit test** | Code that checks that other code gives the right answer. | 12 |
| **Threshold** | The cut-off that turns a score into yes/no. | 06 |
| **Token** | A small piece of a word (about 4 letters). LLMs read, write and bill by tokens. | 10 |
| **Train / test split** | Hiding some examples as a fair quiz the model never studied. | 09 |
| **Type hint** | `x: int`, `-> str`: what goes in and comes out. | 11 |
| **Variable** | A name that points to a value. | 02 |
| **Virtual environment (.venv)** | A private box of packages for one project. | 07 |

## Every chapter's full glossary

Each chapter ends with a glossary of every term it introduces:

| Chapter | Where |
|---|---|
| 01 · Hello, Python | [Appendix B](chapter-01-hello-python/README.md#appendix-b--glossary-every-term-from-chapter-01) |
| 02 · Values and Variables | [Appendix B](chapter-02-values-and-variables/README.md#appendix-b--glossary-every-term-from-chapter-02) |
| 03 · Making Decisions | [Appendix B](chapter-03-making-decisions/README.md#appendix-b--glossary-every-term-from-chapter-03) |
| 04 · Lists and Loops | [Appendix B](chapter-04-lists-and-loops/README.md#appendix-b--glossary-every-term-from-chapter-04) |
| 05 · Dictionaries and JSON | [Appendix B](chapter-05-dictionaries-and-json/README.md#appendix-b--glossary-every-term-from-chapter-05) |
| 06 · Functions | [Appendix B](chapter-06-functions/README.md#appendix-b--glossary-every-term-from-chapter-06) |
| 07 · Files, Errors and the Box | [Appendix B](chapter-07-files-errors-and-the-box/README.md#appendix-b--glossary-every-term-from-chapter-07) |
| 08 · pandas and NumPy | [Appendix B](chapter-08-pandas-and-numpy/README.md#appendix-b--glossary-every-term-from-chapter-08) |
| 09 · A Model You Can Trust | [Appendix B](chapter-09-a-model-you-can-trust/README.md#appendix-b--glossary-every-term-from-chapter-09) |
| 10 · Make It Explain Itself | [Appendix B](chapter-10-make-it-explain-itself/README.md#appendix-b--glossary-every-term-from-chapter-10) |
| 11 · Organize Like an Engineer | [Appendix B](chapter-11-organize-like-an-engineer/README.md#appendix-b--glossary-every-term-from-chapter-11) |
| 12 · Code That Stays Working | [Appendix B](chapter-12-code-that-stays-working/README.md#appendix-b--glossary-every-term-from-chapter-12) |
| 13 · Serve the Model | [Appendix B](chapter-13-serve-the-model/README.md#appendix-b--glossary-every-term-from-chapter-13) |
| 14 · Ship the System | [Appendix B](chapter-14-ship-the-system/README.md#appendix-b--glossary-every-term-from-chapter-14) |

## Course words

| Word | Plain words |
|---|---|
| **Chapter** | One lesson folder. The videos call Chapters 07, 09 and 10 **Modules 1, 2 and 3**. |
| **Part** | A group of chapters: 1 Python from zero · 2 Real data · 3 Machine learning · 4 AI/ML systems engineering. |
| **Stage 1 · Do the lab** | Run the chapter's scripts on your laptop and get its answer. |
| **Stage 2 · Check it** | `python3 check.py N`: the automated check that your numbers match. |
| **The box** | Your virtual environment, `.venv` (Chapter 07). |
| **fraudkit** | The course's fraud-detection package, built in Chapters 11-14. |
| **`make`** | An optional shortcut that runs a named command from a `Makefile` (Mac, Linux, WSL). The shortcut, not the lesson. |
