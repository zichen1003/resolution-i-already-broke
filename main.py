"""Confess, in one funny line, a New Year's resolution already broken.

Running this module does two things with the same sentence: it prints the
line for a human reader and stores it in ``/output/entry.txt`` for the
judge.  If ``/output`` cannot be created or written -- as happens in some
local sandboxes -- the line is written under ``./output/`` instead, so a
local run still produces a checkable artifact rather than crashing after
printing.  The contest gate allows 1 to 160 characters; ``checked``
enforces that cap before anything is printed or saved.
"""

from pathlib import Path

# Setup in the first clause, punchline in the second: the resolution was
# to stop talking to myself, and the committee of me voted it down --
# unanimously, which is the extra twist that lands the joke.
CONFESSION = (
    "I resolved to stop talking to myself, but by 9 a.m. on January 2 "
    "we'd held a meeting and voted unanimously to ignore me."
)

MAX_CHARS = 160  # contest gate: /output/entry.txt holds 1..160 characters

OUTPUT_CANDIDATES = (Path("/output/entry.txt"), Path("output/entry.txt"))


def checked(line: str) -> str:
    """Guard the one-line promise and the gate before printing or saving."""
    if not line or line.strip() != line:
        raise ValueError("the confession must be non-empty and unpadded")
    if len(line) > MAX_CHARS:
        raise ValueError(f"confession is {len(line)} chars, gate is {MAX_CHARS}")
    if len(line.splitlines()) != 1:
        raise ValueError("the confession must fit on a single line")
    if not line.isprintable():
        raise ValueError("the confession must contain only printable characters")
    return line


def persist(line: str) -> Path:
    """Save ``line`` to the first writable candidate path and return it.

    Each attempt writes a temporary sibling and renames it into place,
    then reads the result back: the entry on disk must match the printed
    confession character for character, otherwise the next candidate is
    tried instead of silently leaving a truncated file for the judge.
    """
    last_error: OSError | None = None
    for destination in OUTPUT_CANDIDATES:
        staging = destination.with_suffix(".tmp")
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            staging.write_text(line, encoding="utf-8")
            staging.replace(destination)
            if destination.read_text(encoding="utf-8") != line:
                raise OSError(f"read-back mismatch at {destination}")
            return destination
        except OSError as error:  # try the next location before giving up
            last_error = error
            staging.unlink(missing_ok=True)
    raise OSError("no writable output location") from last_error


def main() -> None:
    line = checked(CONFESSION)
    persist(line)
    print(line)


if __name__ == "__main__":
    main()
