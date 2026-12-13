"""Write this wallet's one-line Yelp review to /output/entry.txt.

The review is a single English line of at most 199 characters, told by a
tired wallet rating the person who keeps emptying it.
"""

import os

MAX_CHARACTERS = 199

REVIEW = (
    "★★☆☆☆ He pays $11.99 a month for a meditation app he opens only "
    "to cancel it, then at 1:47 a.m. panic-buys $43 of 'emergency' "
    "ramen; I'm less a wallet than his anxiety's carry-on."
)


def validate(review: str) -> str:
    """Return the review unchanged, or raise if it breaks the rules."""
    if not review.strip():
        raise ValueError("review must not be blank")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if len(review) > MAX_CHARACTERS:
        raise ValueError(
            f"review is {len(review)} characters; limit is {MAX_CHARACTERS}"
        )
    return review


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(validate(REVIEW))


if __name__ == "__main__":
    main()
