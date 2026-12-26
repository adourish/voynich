"""Round 9 follow-up: count what the readers said gives the slot-table text away, build two better makers,
and ask readers again (a small league table of text-makers).

Readers said the slot-table text (a) breaks the rules for which sign may follow which inside a word,
(b) hardly ever reuses a whole word, (c) puts line-first signs anywhere. Makers compared with real Currier B:
  slot    each place in the word filled on its own (the maker used before)
  chain   each sign chosen from what follows the sign before it in real words (same word lengths)
  stock   every word swapped for a real Currier B word of the same length, drawn from the whole stock
  shuffle the page's own words dealt at random into the same lines

    python src/blind_league.py count      counts only (use python -I)
    python src/blind_league.py ask        build items, ask readers, score
"""
import json
import random
import sys
import tempfile
import threading
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
import geometry_run as geo
import blind_make as bm

SEED = 20261228
OUT = ROOT / "results" / "blind" / "league"
PER = 12


def chain_model(pages_b):
    nxt = defaultdict(Counter)
    for pg in pages_b:
        for _s, ws in pg:
            for w in ws:
                seq = ("^",) + w + ("$",)
                for a, b in zip(seq, seq[1:]):
                    nxt[a][b] += 1
    return {a: (list(c), list(c.values())) for a, c in nxt.items()}


def chain_word(n, model, rng):
    for _ in range(300):
        w, cur = [], "^"
        while len(w) <= n:
            ks, vs = model[cur]
            cur = rng.choices(ks, vs)[0]
            if cur == "$":
                break
            w.append(cur)
        if len(w) == n and cur == "$":
            return tuple(w)
    return tuple(w[:n]) if w else ("o",)


def makers(B, pages, rng):
    slot = geo.positional_model(pages, "B")
    chain = chain_model(B)
    bylen = defaultdict(list)
    for pg in B:
        for _s, ws in pg:
            for w in ws:
                bylen[len(w)].append(w)
    return {"real": B,
            "slot": [bm.slotted(pg, slot, rng) for pg in B],
            "chain": [[(s, [chain_word(len(w), chain, rng) for w in ws]) for s, ws in pg] for pg in B],
            "stock": [[(s, [rng.choice(bylen[len(w)]) for w in ws]) for s, ws in pg] for pg in B],
            "shuffle": [bm.shuffled(pg, rng) for pg in B]}


def count(src):
    real_words = Counter(w for pg in src["real"] for _s, ws in pg for w in ws)
    real_pairs = Counter(p for w, c in real_words.items() for p in zip(w, w[1:]) for _ in range(c))
    first = Counter(ws[0][0] for pg in src["real"] for _s, ws in pg)
    top_first = {s for s, _c in first.most_common(4)}
    out = {}
    for name, pgs in src.items():
        n = pairs = bad = known = rep = same = dbl = lf = 0
        for pg in pgs:
            page_count = Counter(w for _s, ws in pg for w in ws)
            for _s, ws in pg:
                lf += ws[0][0] in top_first
                for i, w in enumerate(ws):
                    n += 1
                    known += w in real_words
                    rep += page_count[w] >= 2
                    same += i > 0 and ws[i - 1] == w
                    for p in zip(w, w[1:]):
                        pairs += 1
                        bad += real_pairs[p] < 5
                        dbl += p[0] == p[1] and p[0] not in ("e", "i")
        lines = sum(len(pg) for pg in pgs)
        out[name] = {"sign pairs inside words that real text (almost) never uses, per 100": round(100 * bad / pairs, 2),
                     "same sign twice in a row (not e or i), per 100 pairs": round(100 * dbl / pairs, 2),
                     "words that are real Currier B words, %": round(100 * known / n, 1),
                     "words whose form comes at least twice on the page, %": round(100 * rep / n, 1),
                     "words the same as the word before, %": round(100 * same / n, 2),
                     "lines starting with one of the 4 commonest line-first signs, %": round(100 * lf / lines, 1)}
    return out


def build(src, rng):
    items, key = [], {}
    for fake in ("slot", "chain", "stock", "shuffle"):
        for n in range(PER):
            two, one = ("real", fake) if n % 2 == 0 else (fake, "real")
            idx = rng.sample(range(len(src["real"])), 3)
            ps = [bm.window(src[two][idx[0]], bm.Q_LINES, rng), bm.window(src[two][idx[1]], bm.Q_LINES, rng),
                  bm.window(src[one][idx[2]], bm.Q_LINES, rng)]
            order = [0, 1, 2]
            rng.shuffle(order)
            texts = bm.reletter([ps[i] for i in order], rng)
            items.append({"test": "Q", "passages": dict(zip("ABC", texts))})
            key[len(items) - 1] = {"maker": fake, "odd": one, "answer": "ABC"[order.index(2)]}
    order = list(range(len(items)))
    rng.shuffle(order)
    public = [{"id": f"Q{new:03d}", **items[old]} for new, old in enumerate(order)]
    sealed = {f"Q{new:03d}": key[old] for new, old in enumerate(order)}
    return public, sealed


def main():
    rng = random.Random(SEED)
    pages = load()
    B = bm.voynich_pages(pages, "B", 14)
    src = makers(B, pages, rng)
    OUT.mkdir(parents=True, exist_ok=True)
    counts = count(src)
    (OUT / "counts.json").write_text(json.dumps(counts, indent=1), encoding="utf-8")
    for name, c in counts.items():
        print(name, json.dumps(c))
    if sys.argv[1:] != ["ask"]:
        return
    public, sealed = build(src, rng)
    (OUT / "items.json").write_text(json.dumps(public, indent=1), encoding="utf-8")
    (OUT / "key.json").write_text(json.dumps(sealed, indent=1), encoding="utf-8")
    import os
    import blind_ask as ba
    ba.OUT = OUT
    work = ba.batches(public)
    sys.path.insert(0, "G:/My Drive/Areas/Keys")
    from keepass_loader import KeePassLoader
    kp = KeePassLoader(db_path="G:/My Drive/Areas/Keys/automation-keys.kdbx",
                       keyfile=os.environ.get("KEEPASS_KEYFILE", r"C:\keys\automation-keys.keyfile"))
    kp.unlock()
    k = kp.get_credentials(title="api-openrouter")["password"]
    cwd = tempfile.mkdtemp(prefix="blindreader_")
    jobs = [(n, (lambda p, m=m: ba.ask_claude(m, p, cwd))) for n, m in ba.CLAUDE]
    jobs += [(n, (lambda p, m=m, c=c: ba.ask_openrouter(m, c, p, k))) for n, m, c in ba.OPENROUTER]
    ts = [threading.Thread(target=ba.run, args=(n, c, work)) for n, c in jobs]
    [t.start() for t in ts]
    [t.join() for t in ts]
    from math import comb
    table = {}
    for fake in ("slot", "chain", "stock", "shuffle"):
        ids = [i for i, v in sealed.items() if v["maker"] == fake]
        row, R, N = {}, 0, 0
        for p in sorted(OUT.glob("answers_*.json")):
            a = json.loads(p.read_text(encoding="utf-8"))["answers"]
            done = [i for i in ids if i in a]
            r = sum(a[i].strip().upper()[:1] == sealed[i]["answer"] for i in done)
            row[p.stem.replace("answers_", "")] = [r, len(done)]
            R += r
            N += len(done)
        pv = sum(comb(N, i) * (1 / 3) ** i * (2 / 3) ** (N - i) for i in range(R, N + 1))
        row["all"] = [R, N, round(pv, 4)]
        table[fake] = row
        print(fake, row)
    cost = {p.stem: round(json.loads(p.read_text(encoding="utf-8")).get("cost", 0), 2) for p in OUT.glob("answers_*.json")}
    (OUT / "scores.json").write_text(json.dumps({"scores": table, "cost": cost}, indent=1), encoding="utf-8")
    print("cost", cost)


if __name__ == "__main__":
    main()
