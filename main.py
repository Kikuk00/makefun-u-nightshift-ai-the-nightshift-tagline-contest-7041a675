"""Nightshift tagline entry for The Nightshift Tagline Contest.

Writes a single fixed tagline to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

Deterministic: no network, no randomness, no file reads outside this
program. The tagline is a constant, so every run produces byte-identical
output.
"""

import os

ENTRY = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and corrects itself in public."
)

MAX_CHARS = 100
MAX_WORDS = 15  # strictly under 15 words


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the contest gate."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 100-char limit")
    if len(text.split()) >= MAX_WORDS:
        raise ValueError(
            f"entry has {len(text.split())} words, must be under 15"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # Round-trip through UTF-8 to prove it is valid UTF-8 text.
    text.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
