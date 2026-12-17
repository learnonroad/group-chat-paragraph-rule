"""Entry for make.fun bounty: The One Reply That Ends Any Group-Chat Argument.

Writes one reply of 25 words or fewer that ends a heated group chat to
entry.txt in the output directory.
"""

import os
from pathlib import Path

RULE = "New rule: whoever sends the next 40-message paragraph "
PENALTY = "has to host, cook, and apologize to everyone's mother."

ENTRY_TEXT = RULE + PENALTY


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
