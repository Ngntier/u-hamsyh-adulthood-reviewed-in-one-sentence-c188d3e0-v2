"""Adulthood, reviewed in one sentence.

Writes my original one-sentence review of adulthood to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader reads /output by default).
"""

from pathlib import Path
import os

# My one-sentence review of adulthood (106 chars, single line).
# Angle: the "laundry chair" everyone owns plus the mystery back pain —
# two universal adult experiences, no meal-prep or Monday jokes.
REVIEW = (
    "Adulthood is a chair piled with clean clothes you'll never fold "
    "and a back that hurts from sleeping wrong."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
