# Does the scribe squeeze the last word to fit the line, and does the stacking test hold line habits fixed?

**Credit:** Reddit user Visible_Judge1104 on r/voynich, in reply to our thread. Their project:
https://github.com/AlaskaBoomJudge/voynich-cracked-tower

**What they say.** Two things.

First, a check on our stacked-repeats test: does the shuffle keep the line-start and word-position habits? Repeats that
fall at line starts would line up on the page without any copying. They suggest dropping the first and last word of each
line, or only sliding a run to spots with the same place in the word.

Second, a line-fitting finding of their own. On one scribe's star pages (scribe 3) they measured almost no link between the
space left on a line and the width of the next word (about -0.01), where seven real manuscripts sat between 0.04 and 0.11.
They note this does not test whether the *last* word on a line gets squeezed to fit, so a test of that is still worth
running.

**Our note.** The first point is exactly the check our geometry test now makes. Our clean null shuffles each word only to
another slot of the same line-third (start, middle or end) and the same length, so line-start and word-position habits are
held fixed; only vertical adjacency is broken. The aligned-twin signal survives it, but it is small — about 1.1 times
chance in Currier A and 1.3 in Currier B — and it fades the further up the page you look. See [../GEOMETRY.md](../GEOMETRY.md).

The second point is a new test we have not run: whether the last word on a line is narrower than a like word mid-line, as
if squeezed to fit. It needs the page photos or word-width measurements, not just the typed text, so it sits with the other
photo-based ideas. A good candidate for a future test, and it would sit well beside our own gaps work ([../GAPS.md](../GAPS.md)).
