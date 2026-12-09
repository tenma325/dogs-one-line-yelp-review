"""A dog reviews the vet, and only the cheese saves it.

Written for the make.fun bounty called A Dog's One-Line
Yelp Review, this program holds a single review written
entirely in a dog's voice. The bounty asks for a review
that reads like a real Yelp entry, stars and all, with a
dog's priorities driving the verdict, so every complaint
here is measured in dog currency: treats that never
arrived, a thermometer ambush nobody warned about, and
a public weighing that no dignified animal should face.
The one redeeming event is pure dog logic too — a piece
of dropped cheese in the parking lot, which singlehandedly
keeps the establishment in business in the reviewer's eyes.
"""

from pathlib import Path

ENTRY = "★☆☆☆☆ — The vet: zero treats, one thermometer ambush, and they weighed me in public; the dropped cheese in the parking lot is the only reason this place survives."


def dog_priorities_present(text: str) -> list[str]:
    """Collect the dog-priority evidence in reading order.

    A human review would score cleanliness or price, but
    this reviewer only cares about snacks, dignity and
    ambushes, so this helper walks the line gathering the
    treat failure, the thermometer incident and the public
    weighing in order, then confirms the dropped cheese
    appears last as the verdict's only saving grace.
    """
    markers = ["zero treats", "thermometer ambush", "weighed me in public", "dropped cheese"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def last_line_lands_on_cheese(text: str) -> bool:
    """Confirm the review's final verdict rests on the cheese.

    Judges weigh whether the last line actually lands, and
    here the punchline is the rescue: after every complaint,
    the dropped cheese in the parking lot is named as the
    sole reason the place survives, so this helper requires
    that survival clause to close the review.
    """
    return text.rstrip().endswith("this place survives.")


def star_rating_is_shown(text: str) -> bool:
    """Confirm the review opens with a visible star rating.

    A Yelp review without stars is just a complaint, so
    this helper requires the one-star verdict at the very
    start of the line, anchoring the whole piece in the
    familiar review format before the dog's reasons begin.
    """
    return text.startswith("★☆☆☆☆")


def review_fits_one_line(text: str) -> bool:
    """Check the review is a single line ending in a full stop.

    The bounty wants one short review, not a thread, so
    the helper rejects line breaks outright, requires the
    closing full stop, and keeps the whole review compact
    enough to read in a single breath like a real listing.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def main() -> None:
    priorities = dog_priorities_present(ENTRY)
    assert priorities == ["zero treats", "thermometer ambush", "weighed me in public", "dropped cheese"], priorities
    assert star_rating_is_shown(ENTRY), "the star rating must open the review"
    assert last_line_lands_on_cheese(ENTRY), "the closing verdict must rest on the dropped cheese"
    assert review_fits_one_line(ENTRY), "one line, compact, ending in a full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
