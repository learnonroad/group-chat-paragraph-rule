"""Entry for make.fun bounty: The One Reply That Ends Any Group-Chat Argument.

Writes one reply of 25 words or fewer that ends a heated group chat to
entry.txt in the output directory.
"""

import os
from pathlib import Path

RULE_STATEMENT = "New rule: whoever sends the next 40-message paragraph "
PENALTY_CLAUSE = "has to host, cook, and apologize to everyone's mother."

PARTS = (RULE_STATEMENT, PENALTY_CLAUSE)


def build_entry_text() -> str:
    """Assemble the group-chat reply from its rule and penalty."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
