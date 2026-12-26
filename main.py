#!/usr/bin/env python3
"""Deliver a one-line joke about a New Year's resolution gone wrong.

Running this script does two things with the same text: it shows the
line on the terminal and it stores the line, exactly as written and
with nothing after it, in the file the judge inspects.  The judge
looks in ``/output``; on a developer machine that directory often
cannot be created, so a plain ``output`` folder next to wherever the
script was launched stands in for it locally.
"""

from pathlib import Path

# Setup: a firm promise to quit the self-talk.  Payoff: barely a day
# later the narrator has multiplied into a committee, complete with a
# meeting and a unanimous vote -- and the person being voted down is
# the narrator.  The speed of the surrender is the joke.
LINE = (
    "I resolved to stop talking to myself, but by 9 a.m. on January 2 "
    "we'd held a meeting and voted unanimously to ignore me."
)

# The gate allows at most this many characters.
MAX_CHARS = 160

# Where the line may land, best option first.
CANDIDATES = (Path("/output/entry.txt"), Path("output/entry.txt"))


def check(text: str) -> str:
    """Hand ``text`` back if it passes every gate rule, else raise.

    The rules, checked in turn: something must actually be there, it
    may not carry leading or trailing blanks, it has to fit the
    character budget, it must be a single line, and every character
    in it has to be printable.
    """
    problems = []
    if not text:
        problems.append("empty text")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} characters exceeds the {MAX_CHARS} limit")
    if any(mark in text for mark in ("\n", "\r")):
        problems.append("more than one line")
    if not text.isprintable():
        problems.append("non-printable characters present")
    if problems:
        raise ValueError("entry rejected: " + "; ".join(problems))
    return text


def store(text: str) -> Path:
    """Put ``text`` in the first candidate file that will take it.

    Candidates are tried in order; one that cannot be created or
    written is passed over for the next.  If every candidate fails,
    the last error is chained onto the exception that escapes, so the
    underlying cause stays visible instead of being swallowed.

    The text is first written to a staging file beside the target and
    then renamed over it, so anyone reading the entry sees either the
    old contents or the complete new line, never a half-written one.
    After the rename the file is read back and compared with the
    intended text; a mismatch counts as a failure of that candidate
    instead of leaving a corrupted entry in place.
    """
    last_error: OSError | None = None
    for target in CANDIDATES:
        staging = target.with_name(target.name + ".tmp")
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            staging.write_text(text, encoding="utf-8")
            staging.replace(target)
            if target.read_text(encoding="utf-8") != text:
                raise OSError(f"read-back mismatch at {target}")
        except OSError as error:
            last_error = error
            staging.unlink(missing_ok=True)
            continue
        return target
    raise OSError("no output location accepted the entry") from last_error


def run() -> None:
    """Check the line, file it away, then echo it to the terminal."""
    line = check(LINE)
    store(line)
    print(line)


if __name__ == "__main__":
    run()
