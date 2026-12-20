"""One Line: The Funniest Excuse for Calling in Sick.

Writes the excuse to /output/entry.txt. The grader mounts /output
read-write; locally the write may fail, so it is guarded and the
line is also printed.
"""

LINE = (
    "I ate gas-station sushi at 2 a.m. to win a bet with my brother; "
    "my stomach has been filing its rebuttal since dawn."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
