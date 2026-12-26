"""Round 9 follow-up: what do readers see that gives the slot-table text away?

In the first run readers told real Currier B from slot-table text 7 times in 10. Here three readers get 10
labelled pairs (a real passage and the slot-table rebuild of the same lines, one secret sign swap for the
whole sheet) and are asked to list the differences as things that can be counted. Their lists are then
counted on the whole text by blind_cues_count.py.

    python src/blind_cues.py
"""
import json
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
import geometry_run as geo
import blind_make as bm

SEED = 20261227
OUT = ROOT / "results" / "blind"
READERS = [("opus-5.5", "claude-opus-5-5"), ("sonnet-5.5", "claude-sonnet-5-5"), ("fable-5.2", "claude-fable-5-2")]

ASK = """Do not use any tools and do not run code: read and answer from reading alone.

Below are 10 pairs of passages in an unfamiliar writing. Every sign has been swapped for a letter by one secret
key, the same key for the whole sheet. Spaces separate words; each row is one line.

In each pair, passage REAL is the original. Passage MADE was produced by a machine: it has the same number of
lines, the same number of words on each line and the same word lengths, and each of its words was built by
picking, for each place in the word, a sign that the original text uses in that place in words of that length.

Your job: say what MADE gets wrong. List up to 10 differences between REAL and MADE, strongest first. Each must
be something a program could count on a large text. For each give:
- difference: one plain sentence
- examples: two or three, quoted from the passages, with the pair number
- count: exactly what to count
- direction: which of REAL or MADE has more of it

Do not say what the text is or what any word means. Describe only form, order and position.

{pairs}
"""


def main():
    rng = random.Random(SEED)
    pages = load()
    B = bm.voynich_pages(pages, "B", 14)
    model = geo.positional_model(pages, "B")
    picks = rng.sample(B, 10)
    real, made = [], []
    for pg in picks:
        i = rng.randrange(0, len(pg) - 9)
        part = pg[i:i + 10]
        real.append([ws for _s, ws in part])
        made.append([ws for _s, ws in bm.slotted(part, model, rng)])
    texts = bm.reletter(real + made, rng)
    pairs = "\n\n".join(f"## Pair {n + 1}\nREAL:\n" + "\n".join(texts[n]) + "\nMADE:\n" + "\n".join(texts[10 + n])
                        for n in range(10))
    prompt = ASK.format(pairs=pairs)
    (OUT / "cues_prompt.txt").write_text(prompt, encoding="utf-8")
    cwd = tempfile.mkdtemp(prefix="blindreader_")
    for name, model_id in READERS:
        r = subprocess.run(["claude", "-p", "--model", model_id, "--output-format", "json", "--disallowedTools",
                            "Bash", "Read", "Write", "Edit", "Glob", "Grep", "WebFetch", "WebSearch", "Agent", "Skill"],
                           input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=1200, cwd=cwd,
                           shell=(os.name == "nt"))
        try:
            text = json.loads(r.stdout).get("result", "")
        except Exception:
            text = r.stdout
        (OUT / f"cues_{name}.md").write_text(text or "", encoding="utf-8")
        print(name, len(text or ""), "chars", flush=True)


if __name__ == "__main__":
    main()
