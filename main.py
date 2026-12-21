"""Entry program: emits one funny text a grandpa would send.

The bounty gate reads /output/entry.txt, so this script writes the
line there, one line, UTF-8.
"""

from pathlib import Path

LINE = (
    "Your grandma hid my hearing aids again, so if I nod at Sunday "
    "dinner, I'm agreeing to nothing. Also I won $4 at bingo. "
    "Drinks are on me. Water."
)


MAX_CHARS = 200


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the bounty gate.

    The gate allows 1..200 characters, so check that here: a future
    edit that lengthens the line fails locally instead of at grading
    time.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line length outside the gate's 1..200 window")
    if "\n" in text or text != text.strip():
        raise ValueError("line must be a single trimmed line")
    return text


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
    except OSError:
        # Local manual run where /output is not writable.
        target = Path("entry.txt")
    target.write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
