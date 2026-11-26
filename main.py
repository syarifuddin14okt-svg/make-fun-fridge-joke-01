"""One-Liner Laughs: write a single funny line to /output/entry.txt.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. The judge is a pairwise comedy
editor weighing, most important first: a real one-line joke with a clear
setup and a payoff; laugh-out-loud funny; a surprise turn; fresh; tight.
"""

import os

LINE = (
    "My smart fridge texted me at 3 a.m.: "
    "'The ice cream is gone. I saw what you did. We need to talk.'"
)


def verify_output():
    """Read the file back as bytes and confirm it matches LINE exactly."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "output does not match LINE"
    print(f"verified {len(raw)} bytes, byte-identical")


def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
