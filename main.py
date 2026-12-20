"""One sick day excuse, revised after Astra review.

Astra's superglue glasses excuse sounded like a real text to a boss, so the line kept the helpline twist and stayed deadpan.
"""

import os

LINE = "I can't come in. I used superglue on my glasses while wearing them, and the helpline asked if I had plans today."


def main() -> None:
    # Guard: collapse stray whitespace so the excuse stays one line.
    line = " ".join(LINE.strip().split())
    assert "\n" not in line and 1 <= len(line) <= 160, f"line length {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
