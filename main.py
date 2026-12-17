#!/usr/bin/env python3
"""Write one funny excuse for being late to work to the output file."""

import os
from pathlib import Path

# Winner from IDEA.md: three-beat escalation (keys -> phone -> resolve)
# with a short punchline; specific, relatable, and safe to say to a boss.
LINE = (
    "Sorry I'm late — my cat sat on my keys, then my phone, "
    "then my resolve. She's management now."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")

    written = output.read_text(encoding="utf-8").strip()
    assert written, "entry must not be empty"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert len(written) <= 130, f"entry too long: {len(written)} chars"
    print(written)
    print(f"({len(written)} chars -> {output})")


if __name__ == "__main__":
    main()
