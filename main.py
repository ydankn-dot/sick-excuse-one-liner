"""Write the one-line sick-day excuse entry."""

import os

LINE = (
    "Sorry, I can't come in: my doctor saw my calendar, diagnosed acute "
    "meeting-itis, and warned one more status update could trigger my "
    "resignation."
)


def _write(path: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main() -> None:
    # Gate self-check: one line, 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip()
    try:
        _write("/output/entry.txt")
    except OSError:
        _write(os.path.join("output", "entry.txt"))


if __name__ == "__main__":
    main()
