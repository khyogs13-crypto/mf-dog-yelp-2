"""Write one dog's Yelp-style review of living with its owner."""

import os
from pathlib import Path


REVIEW = (
    "★★★★☆ He does all the voices reading his texts aloud, forgets my "
    "dinner till I sit by the empty bowl, then warms my blanket in the "
    "dryer and tucks me in like a regular. Would live here again."
)


def output_path() -> Path:
    """Return the entry file inside the grader's output directory."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
