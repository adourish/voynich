"""Blind reading 2: ask several models to read both re-lettered texts and list countable patterns.

Each reader gets both texts (which comes first alternates by reader), is not told which is real, runs no code,
and must give claims a program can count. Answers go to results/read2/answer_<reader>.md. The cost of the outside
models is printed. Run without -I (it needs the vault helper for the outside models).

    python src/read2_ask.py
"""
import json
import os
import sys
import tempfile
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blind_ask import ask_claude
from loader import ROOT

OUT = ROOT / "results" / "read2"
CLAUDE = [("opus-5.5", "claude-opus-5-5"), ("sonnet-5.5", "claude-sonnet-5-5"), ("fable-5.2", "claude-fable-5-2")]
OUTSIDE = [("gpt-5", "openai/gpt-5", 12000), ("gemini-3.1-pro", "google/gemini-3.1-pro-preview", 12000),
           ("grok-4.7", "x-ai/grok-4.7", 10000), ("deepseek-v3.1", "deepseek/deepseek-chat-v3.1", 5000),
           ("qwen3-235b", "qwen/qwen3-235b-a22b-2507", 5000), ("mistral-large", "mistralai/mistral-large-2512", 5000)]

ASK = """Below are two texts, {a} and {b}. Each is 15 sheets of an unknown writing, re-lettered: every sign was replaced by a
letter with a secret key, the same key for both texts. Upper and lower case are different signs. A line starting with
"*" begins a paragraph. Both texts have exactly the same sheets, lines and number of words on each line.

One text is the original. The other was produced by a program built to imitate it. You are not told which.

Do not try to read, decode or translate anything. Do not guess at meanings. Work only from what you can see.

Please answer in this order:

1. PATTERNS IN BOTH. Up to 8 regularities that hold in both texts. One line each.

2. DIFFERENCES. This is the main part. List 12 to 20 ways in which {a} and {b} differ as texts. For each one give:
   - the claim, stated so that a simple program could count it and prove it right or wrong
   - which text has more of it
   - two or three examples, quoting the exact words and the sheet
   Look especially at: how a line relates to the line above it; how neighbouring words relate; what happens at the
   start and end of lines and paragraphs; repeated words and near-repeats (words one sign apart); whether a sheet has
   its own habits; long-range structure across a sheet. Prefer differences you are sure of over many weak ones.

3. WHICH IS THE ORIGINAL? Give your answer ({a} or {b}), a probability, and the three things that most decided it.

4. MEMORY CHECK. Do you recognise this writing or either text from your training? Say plainly yes or no and what, if
   anything, you recognise. This does not affect the task.

=== TEXT {a} ===
{ta}

=== TEXT {b} ===
{tb}
"""


def openrouter(model, cap, prompt, key):
    import urllib.request
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": cap,
                       "usage": {"include": True}, **({"reasoning": {"effort": "medium"}} if "gpt-5" in model else {})}).encode()
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body,
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=900))
    return r["choices"][0]["message"]["content"] or "", float(r.get("usage", {}).get("cost", 0) or 0)


def main():
    texts = {k: (OUT / f"text_{k}.txt").read_text(encoding="utf-8") for k in "XY"}
    prompts = [ASK.format(a=a, b=b, ta=texts[a], tb=texts[b]) for a, b in (("X", "Y"), ("Y", "X"))]
    (OUT / "prompt.txt").write_text(ASK, encoding="utf-8")
    cost, lock = {}, threading.Lock()
    cwd = tempfile.mkdtemp(prefix="read2_")

    def run(i, name, fn):
        path = OUT / f"answer_{name}.md"
        if path.exists() and path.stat().st_size > 500:
            return
        try:
            text, c = fn(prompts[i % 2])
        except Exception as e:
            text, c = f"[error {e}]", 0.0
        path.write_text(f"<!-- reader {name}; first text shown: {'XY'[i % 2]} -->\n\n" + text, encoding="utf-8")
        with lock:
            cost[name] = c
            print(name, len(text), "chars", round(c, 3), flush=True)

    jobs = [threading.Thread(target=run, args=(i, n, lambda p, m=m: ask_claude(m, p, cwd))) for i, (n, m) in enumerate(CLAUDE)]
    sys.path.insert(0, "G:/My Drive/Areas/Keys")
    from keepass_loader import KeePassLoader
    kp = KeePassLoader(db_path="G:/My Drive/Areas/Keys/automation-keys.kdbx",
                       keyfile=os.environ.get("KEEPASS_KEYFILE", r"C:\keys\automation-keys.keyfile"))
    kp.unlock()
    key = kp.get_credentials(title="api-openrouter")["password"]
    jobs += [threading.Thread(target=run, args=(i + 1, n, lambda p, m=m, c=c: openrouter(m, c, p, key))) for i, (n, m, c) in enumerate(OUTSIDE)]
    for j in jobs:
        j.start()
    for j in jobs:
        j.join()
    print("outside cost in dollars:", round(sum(cost.values()), 2))


if __name__ == "__main__":
    main()
