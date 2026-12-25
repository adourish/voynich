# Voynich side project

The Voynich manuscript (Yale, Beinecke MS 408) is a book from the early 1400s in a script nobody can read.
This is a for-fun project. **It does not try to translate the book.** It asks two smaller questions:

1. Does the text behave most like a real language, a secret code (cipher) of one, or nonsense made by a rule?
2. Does any decoding idea still work on pages it has never seen?

**Where things stand (24 December 2026, late evening):** steps 1 to 5 of the plan and three follow-up checks
are done; see `RESULTS.md`. In short: it does not look like a plain language; we cannot tell cipher from
nonsense; the idea that a simple pen habit put the spaces in did not pass, in the first test or in the
follow-up. No decoding was tried and the held-back pages are unopened. Step 6 was not earned.

Three research groups published large tests of question 1 in August to November 2026, so we do not repeat
them. We go after a gap they left: **are the "words" really words, or did a habit of the pen put the spaces in?**

| File | What it is |
|---|---|
| `HANDOFF.md` | Start here if you are doing the work |
| `PLAN.md` | The steps, with predictions and pass marks written before any result |
| `KNOWN.md` | What is already known, with links |
| `SOURCES.md` | Where each file came from, its terms of use, and checksums |
| `TRIED.csv` | A list of everything tried, including failures |
| `src/followup.py` | The three follow-up checks |
| `check2/` | The second agent's own code and output for the follow-ups |
| `RESULTS.md`, `results/` | The answer, the picture and the tables of numbers |
| `check/` | The second agent's own code and output |
| `data/holdout.json` | The pages kept back for the last test |
| `src/`, `tests/` | The loader, the control-text maker, the measures, one script per step, and their tests |

Quick check that it works (Python 3.11 with numpy; matplotlib for the picture):

    python -m unittest discover -s tests
    python src/sanity_check.py
