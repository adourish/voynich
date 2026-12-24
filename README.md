# Voynich side project

The Voynich manuscript (Yale, Beinecke MS 408) is a book from the early 1400s in a script nobody can read.
This is a for-fun project. **It does not try to translate the book.** It asks two smaller questions:

1. Does the text behave most like a real language, a secret code (cipher) of one, or nonsense made by a rule?
2. Does any decoding idea still work on pages it has never seen?

**Where things stand (24 December 2026):** planned and set up. Only a loader check has been run. No analysis yet.

Three research groups published large tests of question 1 in August to November 2026, so we do not repeat
them. We go after a gap they left: **are the "words" really words, or did a habit of the pen put the spaces in?**

| File | What it is |
|---|---|
| `HANDOFF.md` | Start here if you are doing the work |
| `PLAN.md` | The steps, with predictions and pass marks written before any result |
| `KNOWN.md` | What is already known, with links |
| `SOURCES.md` | Where each file came from, its terms of use, and checksums |
| `TRIED.csv` | A list of everything tried, including failures |
| `data/holdout.json` | The pages kept back for the last test |
| `src/`, `tests/` | The loader, the control-text maker and their tests |

Quick check that it works (Python 3.11, nothing to install):

    python -m unittest discover -s tests
    python src/sanity_check.py
