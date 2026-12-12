"""Write the 3-ingredient recipe line to OUTPUT_PATH (/output/entry.txt).

Output contract: exactly one line, 135 characters, no trailing
newline and no trailing whitespace, so the judge reads a single
recipe line. Deterministic: no input, no network, the same LINE
on every run. OUTPUT_PATH is /output/entry.txt, the kit-required
output path for this program/v1 competition.

The line names three ingredients -- cherry tomatoes, sourdough
and butter -- and the one small trick that makes it taste
expensive: roasting in a ripping-hot pan until the butter browns
and smells nutty, finished with flaky salt.
"""

import os

LINE = "Cherry tomatoes, sourdough and butter, roasted in a ripping-hot pan until the butter browns and smells nutty, finished with flaky salt."
OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 135


def validate_line():
    """Fail hard if LINE breaks the output contract, before any write."""
    if len(LINE) != EXPECTED_LENGTH or LINE != LINE.strip():
        raise ValueError(
            "LINE must be exactly 135 characters with no leading or "
            "trailing whitespace"
        )


def main():
    validate_line()
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
