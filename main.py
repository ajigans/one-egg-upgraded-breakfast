"""One-egg breakfast entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "Fry the egg in brown butter, slide it onto garlicky yogurt, and "
    "spoon over chilli crisp and soft herbs: runny yolk, tangy cream, crunch "
    "and heat in every bite."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 180, "the line must fit 180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
