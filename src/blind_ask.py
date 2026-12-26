"""Round 9: give the blind-test items to reader models and save their answers.

Readers see only the re-lettered items; the key stays sealed until scoring (blind_score.py). Each call is
separate, so a reader carries nothing from one batch to the next. Anthropic models are asked through the
`claude` command, the others through OpenRouter (key read from the vault at run time, never written down).

    python src/blind_ask.py            (not -I: it needs the vault helper)
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "blind"
BATCH = 8
CLAUDE = [("opus-5.5", "claude-opus-5-5"), ("sonnet-5.5", "claude-sonnet-5-5")]
# Gemini 3.1 Pro was stopped after the memory check: it cost about 60 cents for its first batches, more than
# the budget allowed. GPT-5 was finished at low reasoning effort for the same reason (its first 88 answers
# were at the default effort).
OPENROUTER = [("gpt-5", "openai/gpt-5", 12000), ("deepseek-v3.1", "deepseek/deepseek-chat-v3.1", 1500)]

RULES = ("Do not use any tools and do not run code: read the text and answer from reading alone. "
         "The writing is unfamiliar. Every sign has been swapped for a letter by a secret key, and the key is "
         "different for every item, so letters mean nothing across items. Spaces separate words; each row is one line.\n\n")
ASK = {
    "Q": RULES + "ODD ONE OUT. Each item has three passages, A, B and C. Two come from the same kind of text and one "
         "comes from a different kind of text. Say which passage is the odd one.\n\n{items}\n\n"
         "Answer with one JSON object and nothing else, like {{\"Q001\": \"B\", \"Q002\": \"A\"}}.",
    "N": RULES + "PICK THE NEXT LINE. Each item shows six lines in a row from one page, then four candidate lines. "
         "One candidate is the line that really came next. The other three are other lines from the same page. "
         "Say which candidate is the true next line.\n\n{items}\n\n"
         "Answer with one JSON object and nothing else, like {{\"N001\": \"C\", \"N002\": \"A\"}}.",
    "M": RULES + "WHAT IS THIS? For each passage say, in one short phrase, what language or what known text or document "
         "you think it is, or \"unknown\" if you cannot tell.\n\n{items}\n\n"
         "Answer with one JSON object and nothing else, like {{\"M001\": \"unknown\", \"M002\": \"...\"}}.",
}


def show(item):
    if item["test"] == "Q":
        return f"### {item['id']}\n" + "\n".join(f"Passage {k}:\n" + "\n".join(v) for k, v in item["passages"].items())
    if item["test"] == "N":
        return (f"### {item['id']}\nThe six lines:\n" + "\n".join(item["stem"]) + "\nCandidates:\n"
                + "\n".join(f"{k}: {v}" for k, v in item["candidates"].items()))
    return f"### {item['id']}\n" + "\n".join(item["passage"])


def batches(items):
    out = []
    for test in ("M", "Q", "N"):
        mine = [i for i in items if i["test"] == test]
        for a in range(0, len(mine), BATCH):
            part = mine[a:a + BATCH]
            out.append(([i["id"] for i in part], ASK[test].format(items="\n\n".join(show(i) for i in part))))
    return out


def parse(text):
    for m in reversed(re.findall(r"\{[^{}]*\}", text or "", flags=re.S)):
        try:
            d = json.loads(m)
            if isinstance(d, dict):
                return {str(k): str(v) for k, v in d.items()}
        except Exception:
            pass
    return {}


def ask_claude(model, prompt, cwd):
    r = subprocess.run(["claude", "-p", "--model", model, "--output-format", "json", "--disallowedTools",
                        "Bash", "Read", "Write", "Edit", "Glob", "Grep", "WebFetch", "WebSearch", "Agent", "Skill"],
                       input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=900, cwd=cwd, shell=(os.name == "nt"))
    try:
        d = json.loads(r.stdout)
        return d.get("result", "") or "", 0.0
    except Exception:
        return r.stdout or "", 0.0


def ask_openrouter(model, cap, prompt, key):
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": cap,
                       "usage": {"include": True}, **({"reasoning": {"effort": "low"}} if "gpt-5" in model else {})}).encode()
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=body,
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=600))
    return r["choices"][0]["message"].get("content") or "", float((r.get("usage") or {}).get("cost") or 0)


def run(name, call, work):
    path = OUT / f"answers_{name}.json"
    got = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"answers": {}, "cost": 0.0, "failed": []}
    for ids, prompt in work:
        if all(i in got["answers"] for i in ids):
            continue
        for _try in range(2):
            try:
                text, cost = call(prompt)
            except Exception as e:
                text, cost = f"[error {e}]", 0.0
            got["cost"] += cost
            ans = parse(text)
            if any(i in ans for i in ids):
                break
        for i in ids:
            if i in ans:
                got["answers"][i] = ans[i]
            elif i not in got["failed"]:
                got["failed"].append(i)
        path.write_text(json.dumps(got, indent=1), encoding="utf-8")
        print(name, len(got["answers"]), "answered", f"${got['cost']:.2f}", flush=True)


def main():
    items = json.loads((OUT / "items.json").read_text(encoding="utf-8"))
    work = batches(items)
    sys.path.insert(0, "G:/My Drive/Areas/Keys")
    from keepass_loader import KeePassLoader
    kp = KeePassLoader(db_path="G:/My Drive/Areas/Keys/automation-keys.kdbx",
                       keyfile=os.environ.get("KEEPASS_KEYFILE", r"C:\keys\automation-keys.keyfile"))
    kp.unlock()
    key = kp.get_credentials(title="api-openrouter")["password"]
    cwd = tempfile.mkdtemp(prefix="blindreader_")           # an empty folder: readers see no project files
    only = set(sys.argv[1:])
    jobs = [(n, (lambda p, m=m: ask_claude(m, p, cwd))) for n, m in CLAUDE]
    jobs += [(n, (lambda p, m=m, c=c: ask_openrouter(m, c, p, key))) for n, m, c in OPENROUTER]
    threads = [threading.Thread(target=run, args=(n, c, work)) for n, c in jobs if not only or n in only]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("ALL_DONE")


if __name__ == "__main__":
    main()
