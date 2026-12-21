"""Funniest One-Line Excuse for Hitting Snooze — entry for make.fun.

Writes the excuse to /output/entry.txt (override the directory with
MAKEFUN_OUTPUT_DIR or MAKEFUN_OUTPUT for local testing).
"""

import os

LINE = (
    "Dear alarm, five more minutes, please — I was finally winning "
    "in my dream, and I refuse to lose to a beeping rectangle."
)

MAX_CHARS = 200


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate allows {MAX_CHARS}")

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
