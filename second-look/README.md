# A second look at the tie between words

An older AI model worked on the tie by itself. It was given the open pages, a few old books and [TASK.md](TASK.md), and
wasn't shown our results. It wrote [PREDICTIONS.md](PREDICTIONS.md) before looking at the second half of the pages, and 21
of its 22 checks held. The full answer is in [REPORT.md](REPORT.md). No person has checked it.

In short: the first sign of a word depends on the last sign of the word before, and on very little else. The tie gets
weaker across a gap, and is about zero across a drawing or a line end.

## Read it with care

- Its "one-sign machine" was trained on the book. It describes the tie; it doesn't explain where it came from.
- "A pen habit" is its reading, not something it showed. The strongest pair, `y` then `q`, is rare inside words, so it looks
  more like a rule about word edges.
- There are few drawings between words, so that part isn't firm.
- Much of this had been found by others. See [SEARCH.md](../SEARCH.md).
