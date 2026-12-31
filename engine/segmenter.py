
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class TextSegment:
    """A text segment with exact offsets in the original request."""

    text: str
    start: int
    end: int


ABBREVIATIONS = {
    "dr.", "mr.", "mrs.", "ms.", "prof.",
    "sr.", "jr.", "st.", "vs.", "etc.",
    "e.g.", "i.e."
}


def segment_text(text: str) -> list[TextSegment]:
    """
    Split request text into sentence-like segments.

    Preserves source wording, punctuation, and offsets.
    Offsets are zero-based and end-exclusive.
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        return []

    segments = []
    start = 0
    i = 0

    while i < len(text):
        # A line break creates a segment boundary.
        if text[i] == "\n":
            segment = _make_segment(text, start, i)

            if segment:
                segments.append(segment)

            start = i + 1
            i += 1
            continue

        # Sentence-ending punctuation followed by whitespace or end.
        if text[i] in ".!?" and (
            i + 1 == len(text) or text[i + 1].isspace()
        ):
            if text[i] == "." and _is_abbreviation(text, i):
                i += 1
                continue

            segment = _make_segment(text, start, i + 1)

            if segment:
                segments.append(segment)

            start = i + 1
            i += 1
            continue

        i += 1

    # Final remaining text.
    segment = _make_segment(text, start, len(text))

    if segment:
        segments.append(segment)

    return segments


def _is_abbreviation(text: str, punctuation_index: int) -> bool:
    """Check whether a period belongs to a common abbreviation."""

    prefix = text[:punctuation_index + 1]
    token_match = re.search(r"\b[\w.]+$", prefix)

    if not token_match:
        return False

    token = token_match.group().lower()

    return token in ABBREVIATIONS


def _make_segment(
    text: str,
    start: int,
    end: int
) -> TextSegment | None:
    """Trim boundary whitespace without modifying source text."""

    while start < end and text[start].isspace():
        start += 1

    while end > start and text[end - 1].isspace():
        end -= 1

    if start >= end:
        return None

    return TextSegment(
        text=text[start:end],
        start=start,
        end=end,
    )
