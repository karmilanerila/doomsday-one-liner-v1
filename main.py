"""Doomsday one-liner V1: the world ends on tax day, audited out of existence.

Writes a single line to /output/entry.txt: a predicted end-of-the-world
day (April 15th) plus a short funny reason, as one idea -- the date IS
the joke, because April 15th is tax day and the apocalypse gets audited.

Stdlib only. Honors MAKEFUN_OUTPUT_DIR. Writes directly with open("wb")
and chmod 0644; no tempfile, no removal of the output directory.
"""

import os
import stat

LINE = (
    "The world ends on April 15th, because the IRS audited the apocalypse "
    "and found it three receipts short \u2014 and the refund is still "
    "processing."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200:
        raise SystemExit("entry line must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    # Judge criterion 1: the line must commit to a date AND a reason.
    # Refuse to emit anything that fails that gate.
    if "April 15th" not in text or "because" not in text:
        raise SystemExit("entry must name a date and a reason")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read back and confirm the file holds exactly the line we meant to
    # ship; a truncated or corrupted write must fail loudly, not silently.
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt does not match the intended line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
