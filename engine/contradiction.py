
import re
from dataclasses import dataclass

from engine.segmenter import segment_text


@dataclass(frozen=True)
class Contradiction:
    category: str
    first_quote: str
    first_start: int
    first_end: int
    second_quote: str
    second_start: int
    second_end: int
    reason: str
    status: str = "unclear"
    origin: str = "rule"


CONFLICT_RULES = [
    {
        "category": "authentication",
        "positive": [
            r"\b(only|must|requires?)\b.{0,40}\b(logged in|login|"
            r"registered users|authenticated users)\b",
        ],
        "negative": [
            r"\b(without|no need for|does not require)\b.{0,40}\b(login|"
            r"logging in|registration|account)\b",
            r"\b(anyone|all visitors|every visitor)\b.{0,40}\b("
            r"without logging in|without an account|without registration)\b",
        ],
        "reason": (
            "One statement requires authentication while another "
            "appears to allow access without it."
        ),
    },
    {
        "category": "feature_scope",
        "positive": [
            r"\b(include|provide|support|add|enable|allow)\b.{0,50}\b("
            r"online ordering|payments?|login|registration|booking|"
            r"search|notifications?)\b",
        ],
        "negative": [
            r"\b(no|not|never|exclude|without|do not|does not|"
            r"should not|must not)\b.{0,50}\b("
            r"online ordering|payments?|login|registration|booking|"
            r"search|notifications?)\b",
        ],
        "reason": (
            "One statement appears to require a feature while another "
            "appears to exclude or prohibit it."
        ),
    },
    {
        "category": "platform",
        "positive": [
            r"\b(only|exclusively)\b.{0,30}\b(android|ios|iphone|ipad)\b",
        ],
        "negative": [
            r"\b(both|all|android and ios|ios and android|"
            r"cross[- ]platform)\b",
        ],
        "reason": (
            "The statements may specify conflicting mobile platform coverage."
        ),
    },
]


# Deadline vocabulary for identifying alternative timeframes.
NUMBER_WORDS = (
    r"(?:one|two|three|four|five|six|seven|eight|nine|ten|"
    r"eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
    r"seventeen|eighteen|nineteen|twenty|thirty|forty|"
    r"fifty|sixty|ninety|\d+)"
)

DATE_PHRASE = (
    r"(?:"
    r"today|tomorrow|soon|asap|"
    r"(?:next|this)\s+(?:week|month|year)|"
    r"end\s+of\s+(?:the\s+)?(?:month|week|year)|"
    rf"{NUMBER_WORDS}\s+(?:days?|weeks?|months?|years?)|"
    r"(?:january|february|march|april|may|june|july|"
    r"august|september|october|november|december)"
    r"\s+\d{1,2}(?:st|nd|rd|th)?|"
    r"\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?"
    r")"
)

DEADLINE_MENTION_PATTERN = re.compile(
    rf"\b"
    rf"(?:(?:maybe|perhaps|possibly|ideally|hopefully|around|"
    rf"approximately)\s+)?"
    rf"(?:(?:by|before|within|in|on|at)\s+)?"
    rf"(?:the\s+)?"
    rf"{DATE_PHRASE}"
    rf"\b",
    re.IGNORECASE,
)

DEADLINE_ALTERNATIVE_PATTERN = re.compile(
    r"\b(?:or|alternatively|instead|but)\b",
    re.IGNORECASE,
)

DEADLINE_CONFLICT_REASON = (
    "The request gives alternative delivery timeframes. "
    "The intended deadline needs clarification."
)


def detect_contradictions(text: str) -> list[Contradiction]:
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        return []

    segments = segment_text(text)
    contradictions = []

    # Existing contradiction rules.
    for rule in CONFLICT_RULES:
        positive_matches = _find_matching_segments(
            segments, rule["positive"]
        )
        negative_matches = _find_matching_segments(
            segments, rule["negative"]
        )

        for positive in positive_matches:
            for negative in negative_matches:
                if positive.start == negative.start:
                    continue

                contradictions.append(
                    Contradiction(
                        category=rule["category"],
                        first_quote=positive.text,
                        first_start=positive.start,
                        first_end=positive.end,
                        second_quote=negative.text,
                        second_start=negative.start,
                        second_end=negative.end,
                        reason=rule["reason"],
                    )
                )

    # New deadline alternative detection.
    contradictions.extend(
        _find_deadline_contradictions(text)
    )

    return _remove_duplicate_pairs(contradictions)


def _find_deadline_contradictions(text: str) -> list[Contradiction]:
    matches = list(DEADLINE_MENTION_PATTERN.finditer(text))
    contradictions = []

    for index, first in enumerate(matches):
        for second in matches[index + 1:]:

            # Only consider alternatives within the same sentence.
            between = text[first.end():second.start()]

            if re.search(r"[.!?]", between):
                break

            # The two dates must be explicitly connected as alternatives.
            if not DEADLINE_ALTERNATIVE_PATTERN.search(between):
                continue

            contradictions.append(
                Contradiction(
                    category="deadline",
                    first_quote=first.group(0),
                    first_start=first.start(),
                    first_end=first.end(),
                    second_quote=second.group(0),
                    second_start=second.start(),
                    second_end=second.end(),
                    reason=DEADLINE_CONFLICT_REASON,
                )
            )

    return contradictions


def _find_matching_segments(segments, patterns):
    matches = []

    for segment in segments:
        if any(
            re.search(pattern, segment.text, re.IGNORECASE)
            for pattern in patterns
        ):
            matches.append(segment)

    return matches


def _remove_duplicate_pairs(contradictions):
    unique = []
    seen = set()

    for item in contradictions:
        key = (
            item.category,
            min(item.first_start, item.second_start),
            max(item.first_start, item.second_start),
        )

        if key not in seen:
            seen.add(key)
            unique.append(item)

    return unique
