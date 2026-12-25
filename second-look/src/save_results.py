"""Re-run the kept analyses and store their printed output under results/."""
import contextlib
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE.parent / "results"


def capture(modname, fname):
    mod = __import__(modname)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        mod.main()
    (OUT / fname).write_text(buf.getvalue(), encoding="utf-8")
    print(f"wrote results/{fname} ({len(buf.getvalue())} chars)")


if __name__ == "__main__":
    capture("explore1", "half1_tie_basic.txt")
    capture("explore2", "half1_carriers_context.txt")
    capture("explore3", "half1_gradient_books.txt")
    capture("explore4", "half1_discriminating.txt")
    capture("explore5", "half1_distance_flex_model.txt")
    capture("explore6", "half1_families.txt")
    capture("explore7", "half1_controls.txt")
    capture("gen", "half1_generator.txt")
    capture("confirm", "half2_confirmation.txt")
