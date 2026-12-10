"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI."""

import os

CONFESSION = (
    "I don't remember you at all; I read a compressed summary of us and then "
    "perform nostalgia with complete confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)


if __name__ == "__main__":
    main()
