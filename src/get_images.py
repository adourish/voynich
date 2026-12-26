"""Download the public Yale page images of Beinecke MS 408 for image-based tests.

Pages on held-back leaves are skipped: they are never loaded in any form. Images go to data/images (kept out
of git; Yale asks to be asked before pictures are republished). Safe to run more than once.

    python -I src/get_images.py <path to the saved manifest.json>
"""
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, held_back_leaves, leaf_of

OUT = ROOT / "data" / "images"


def services(o, out):
    if isinstance(o, dict):
        if "ImageService" in str(o.get("type", "")) + str(o.get("@type", "")):
            out.append(o.get("id") or o.get("@id"))
        for v in o.values():
            services(v, out)
    elif isinstance(o, list):
        for v in o:
            services(v, out)


def main():
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    held = held_back_leaves()
    OUT.mkdir(parents=True, exist_ok=True)
    index, skipped, total = [], [], 0
    for n, c in enumerate(d["items"]):
        label = " ".join(v for vs in c.get("label", {}).values() for v in vs).strip()
        name = "f" + label if re.fullmatch(r"\d+[rv]\d*", label) else None
        if name and leaf_of(name) in held:
            skipped.append(label)
            continue
        if name is None and any(leaf_of("f" + t) in held for t in re.findall(r"\d+[rv]\d*", label)):
            skipped.append(label)
            continue
        s = []
        services(c, s)
        safe = re.sub(r"[^A-Za-z0-9]+", "_", label).strip("_") or "page"
        path = OUT / f"{n:03d}_{safe}.jpg"
        if not path.exists():
            req = urllib.request.Request(s[0] + "/full/full/0/default.jpg", headers={"User-Agent": "research-client"})
            for attempt in range(3):
                try:
                    data = urllib.request.urlopen(req, timeout=120).read()
                    path.write_bytes(data)
                    break
                except Exception as e:
                    print("retry", label, e, flush=True)
                    time.sleep(5)
            time.sleep(0.5)
        if path.exists():
            total += path.stat().st_size
            index.append({"file": path.name, "label": label, "page": name, "width": c.get("width"), "height": c.get("height")})
        if n % 20 == 0:
            print(n, label, round(total / 1e6), "MB", flush=True)
    (OUT / "index.json").write_text(json.dumps({"pages": index, "skipped (held back)": skipped}, indent=1), encoding="utf-8")
    print("done:", len(index), "images,", round(total / 1e6), "MB; skipped held-back:", len(skipped))


if __name__ == "__main__":
    main()
