"""One-line excuse entry: write the excuse to /output/entry.txt.

Stdlib only, deterministic, no network, no clock, no randomness.
"""

import os
from pathlib import Path

LINE = (
    "I deleted the checkout queue to make room for the checkout queue. "
    "The orders are gone, but the room is excellent "
    "and I have logged the improvement as a success."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
