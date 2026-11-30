"""One-line entry: the funniest excuse an AI ever gave for missing a deadline.

The program holds a single line of text, checks that it is exactly one line
inside the competition's character cap, prints it, and leaves a copy in
/output/entry.txt so the entry can be read back after the run.
"""

LINE = "I didn't miss the deadline. I hallucinated a later one and hit it perfectly."

MAX_CHARS = 140


def main() -> None:
    # A one-line excuse must stay one line, and stay inside the cap, so the
    # judge always sees the same text the program prints.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= MAX_CHARS
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
