"""Write a one-sentence product review of being human.

The review is a fixed, deterministic string of at most 25 words that
closes with a star rating. It is written to /output/entry.txt, the
path the competition harness reads, creating the directory first so
the program does not depend on the current working directory.
"""

from pathlib import Path

REVIEW = (
    "Great graphics, terrible battery: eight hours of charging, "
    "three meals, and I still crash whenever someone says 'we need "
    "to talk' — ★★☆☆☆"
)


def check(review: str) -> str:
    """Fail loudly rather than emit a review outside the gate."""
    if len(review.split()) > 25:
        raise ValueError(f"review is {len(review.split())} words, gate is 25")
    if "\n" in review or not review.endswith("★★☆☆☆"):
        raise ValueError("review must be one line closing with a star rating")
    return review


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
