"""Wallet Horoscopes for Next Week.

Writes one funny one-line wallet horoscope to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set, for local runs).

make.fun competition:
  u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969
"""

import os
import sys

ENTRY = (
    "Next week, your rising sign is your first transaction: "
    "a 2am swap for a coin that no longer exists."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert len(line.split()) <= 20, f"entry must be <=20 words, got {len(line.split())}"

    # The entry file must end without a trailing newline: the kit expects
    # exactly the 99-character line, nothing after it.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)

    print(f"Wrote {len(line)} characters ({len(line.split())} words) to {path}")
    print(line)

    # Verify what was actually written: no trailing newline, same length.
    with open(path, "rb") as f:
        raw = f.read()
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    assert len(raw.decode("utf-8")) == len(line), "entry.txt length mismatch"
    assert raw.decode("utf-8") == line, "entry.txt content mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
