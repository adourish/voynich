"""Part 1: manuscript A, B, all; and controls cut to the same pages."""
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "check"))
from core import ms_lines, control_lines, measure, fmt, subset  # noqa: E402

which = sys.argv[1] if len(sys.argv) > 1 else "ms"
nshuf = 50
ms = ms_lines()
t0 = time.time()
if which == "ms":
    for name, pages in [("A", subset(ms, "language", "A")), ("B", subset(ms, "language", "B")), ("all", ms)]:
        r, T = measure(pages, "glyph", nshuf)
        print(f"MS {name} tokens={r['tokens']} pairs={r['pairs']} le={r['le_pairs']} Hw={r['Hword']:.3f}")
        print("   ", fmt(r), flush=True)
else:
    names = sys.argv[2:]
    for cname in names:
        cp = control_lines(cname, ms)
        unit = "glyph" if cname.startswith(("self_copy", "table_grille")) else "char"
        for lang in ("A", "B", "all"):
            pages = cp if lang == "all" else subset(cp, "language", lang)
            r, T = measure(pages, unit, nshuf)
            print(f"{cname} {lang} tokens={r['tokens']} Hw={r['Hword']:.3f}")
            print("   ", fmt(r), flush=True)
print("secs", round(time.time() - t0))
