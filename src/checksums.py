"""Print a table of file sizes and SHA-256 checksums for SOURCES.md.  --check compares with it."""
import hashlib
import sys

from loader import ROOT

FOLDERS = ("data/transliteration", "data/raw", "data/compare")


def rows():
    for folder in FOLDERS:
        for path in sorted((ROOT / folder).iterdir()):
            blob = path.read_bytes()
            yield f"| `{folder}/{path.name}` | {len(blob):,} | `{hashlib.sha256(blob).hexdigest()}` |"


if __name__ == "__main__":
    if "--check" in sys.argv:
        listed = (ROOT / "SOURCES.md").read_text(encoding="utf-8")
        bad = [r for r in rows() if r not in listed]
        print("all files match SOURCES.md" if not bad else "changed or not listed:\n" + "\n".join(bad))
        raise SystemExit(bool(bad))
    print("\n".join(rows()))
