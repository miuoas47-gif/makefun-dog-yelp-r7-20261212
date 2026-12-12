#!/usr/bin/env python3
"""Print a dog's one-line Yelp review of living with its human."""

REVIEW = (
    "★★☆☆☆: His vacuum screams under my bed, belly rubs pause for Zoom "
    "calls, and 'walkies soon' at 6:00 means 6:41—lease renewed nightly "
    "for the 9:15 cheese tax and warm laundry pile."
)

MAX_LENGTH = 190


def validate_review(review: str) -> str:
    """Return the review if it is a single non-empty line within the cap."""
    if not review.strip():
        raise ValueError("review must not be empty")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be exactly one line")
    if len(review) > MAX_LENGTH:
        raise ValueError(f"review is {len(review)} characters; max is {MAX_LENGTH}")
    if review != review.strip():
        raise ValueError("review must not have leading or trailing whitespace")
    rating = review[:5]
    if len(rating) != 5 or any(star not in "★☆" for star in rating):
        raise ValueError("review must open with a five-star rating")
    return review


def main() -> None:
    print(validate_review(REVIEW))


if __name__ == "__main__":
    main()
