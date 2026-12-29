"""Write the umbrella's one-sentence excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "A hundred drizzles never tested me, so when that storm grabbed my loose "
    "rib and flipped me inside out at the bus stop, I panicked and quit "
    "mid-shift: I was decorative, not waterproof."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
