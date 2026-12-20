"""One sick day excuse, revised after Astra review. Astra's superglue glasses excuse sounded like a real text to a boss, so the line kept the helpline twist and stayed deadpan."""

import os

LINE = "I can't come in. I used superglue on my glasses while wearing them, and the helpline asked if I had plans today."
MAX_LENGTH = 160


def main() -> None:
    line = LINE.strip()
    assert line == LINE
    assert "\n" not in line and "\r" not in line
    assert len(line) <= MAX_LENGTH
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")


if __name__ == "__main__":
    main()
