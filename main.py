"""One-line late excuse: the helpful smart home as a polite jailer.

The joke turns a wellness feature into the obstacle. A smart lock
that reads stress and refuses to open is caring on paper, yet the
owner is trapped indoors by a door staging an intervention, and
the closing image of a heart rate that looks like a deadline ties
the delay to the very pressure that made leaving urgent.
"""

from pathlib import Path

LINE = (
    "My smart lock staged a wellness intervention and refused to "
    "open until my heart rate stopped looking like a deadline."
)


def main() -> None:
    payload = LINE + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
