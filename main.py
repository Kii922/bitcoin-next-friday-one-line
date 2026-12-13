"""Bitcoin Next Friday: one number, one reason.

Writes the single approved entry line to entry.txt in the output
directory the grader provides.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "$49,850 \u2014 oversold bounce continues, "
    "but $50k resistance caps the week."
)
MAX_CHARS = 160
MAX_WORDS = 20


def check_line(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is over {MAX_WORDS} words")
    return line


def output_dir() -> Path:
    """Where entry.txt belongs: the grader's dir, else beside main.py."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    line = check_line(ENTRY_LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
