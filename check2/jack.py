"""Delete-one-page jackknife of the manuscript's LINE-END LINK (noise estimate)."""
import sys, numpy as np
from common import *
for commas in ("split", "join"):
    for lang in "BA":
        T = manuscript(lang, commas)
        vals = [Prepared(T[:i] + T[i + 1:]).measure(30, i, want=("line",))["line"] for i in range(len(T))]
        n = len(vals); se = np.sqrt((n - 1) / n * np.sum((np.array(vals) - np.mean(vals)) ** 2))
        print(commas, lang, "pages", n, "jackknife SE of LINE-END LINK %.4f" % se, flush=True)
