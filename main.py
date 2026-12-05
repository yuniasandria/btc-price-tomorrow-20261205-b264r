"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt (or ENTRY_OUT / MAKEFUN_OUTPUT_DIR when set).

Pure standard library, deterministic, no network access. The text is a
fixed constant, so every run writes byte-identical output.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $44,500 on December 6. "
    "The $3.8B liquidation flush bottomed at $40,833, and dip buyers "
    "defending that low plus short covering lift BTC back toward the "
    "prior close."
)


def _candidate_paths():
    paths = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        paths.append(os.path.join(entry_out, "entry.txt"))
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        paths.append(os.path.join(makefun_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    return paths


def main():
    data = ENTRY_TEXT.encode("utf-8")
    written = False
    seen = set()
    for path in _candidate_paths():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            written = True
        except OSError:
            continue
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())
