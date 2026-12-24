"""Write one funny line about a New Year's resolution already broken."""

from pathlib import Path

LINE = (
    "I resolved to stop talking to myself, but by 9 a.m. on January 2 "
    "we'd held a meeting and the vote to ignore me was unanimous."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
