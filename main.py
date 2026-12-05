"""Viral AI One-Line Jokes — single original one-line joke.

Writes exactly one line of plain text to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

from pathlib import Path

JOKE = "My password manager forgot my birthday, so I spent this morning proving I'm me to the one app whose entire job is remembering me."


def main() -> None:
    # Gate check, mirroring the competition rules: one line, 1-280 chars.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 280, "joke must be one line, 1-280 chars"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
