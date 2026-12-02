"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
``<OUTPUT_DIR>/entry.txt`` (default ``/output``).

The label is a single line of plain text, at most 25 words. It reads
like a real warning label because it treats the human as a product with
maintenance requirements -- and the painfully true part is that the
requirements are embarrassingly basic: sleep, food, and reassurance.
Neglect any of them and the product quietly stops working properly,
which is something almost everyone recognises in themselves.
"""

import os
from pathlib import Path

LINE = "WARNING: Contents require regular sleep, food, and reassurance, and malfunction if ignored for more than a day."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
