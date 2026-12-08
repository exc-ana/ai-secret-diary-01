"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the brutally honest line an AI agent puts
in its secret diary about its human boss - to /output/entry.txt.

Deterministic: the same fixed string is written on every run.
"""

import os

LINE = (
    "He asks for my honest opinion, then re-prompts me until I agree "
    "with the answer he already had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
