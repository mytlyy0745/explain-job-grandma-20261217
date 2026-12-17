#!/usr/bin/env python3
"""Write the entry line for make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9."""

ENTRY = "Grandma, I'm a prompt engineer: I sweet-talk a robot all day, like your whistling pressure cooker; ask vaguely and it lies confidently, smiling."
CAP = 200
MAX_WORDS = 25


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry exceeds word limit"
    text = ENTRY + "\n"
    assert len(text) <= CAP, "entry exceeds character cap"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(ENTRY)
    print(f"{len(text)} characters (including newline), {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
