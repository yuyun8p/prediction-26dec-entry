"""One eerily plausible prediction for everyday life in 2030."""

import os

ENTRY = (
    "In 2030, your AI will book the dentist, argue with your insurer "
    "and reschedule both before breakfast — and you'll still be hunting "
    "for the matching sock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
