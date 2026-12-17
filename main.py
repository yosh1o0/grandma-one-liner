"""Write grandma's funniest one-line text to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Dear, I joined the gym. The instructor said 'feel the burn,' "
    "so I brought cookies for everyone instead."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
