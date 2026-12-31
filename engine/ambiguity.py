
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Ambiguity:
    term: str
    start: int
    end: int
    reason: str


VAGUE_TERMS = {
    "modern": "The meaning of modern is subjective and needs clarification.",
    "clean": "The intended meaning of clean needs clarification.",
    "professional": "The expected professional appearance needs clarification.",
    "simple": "The expected level of simplicity needs clarification.",
    "easy to use": "The expected usability criteria need clarification.",
    "user-friendly": "The expected user-friendly behavior needs clarification.",
    "user friendly": "The expected user-friendly behavior needs clarification.",
    "intuitive": "The expected intuitive behavior needs clarification.",
    "fast": "The required speed or performance target is not specified.",
    "quickly": "The required completion time is not specified.",
    "asap": "ASAP does not specify an exact deadline.",
    "high-quality": "The expected quality criteria need clarification.",
    "beautiful": "The expected visual appearance is subjective.",
    "attractive": "The expected visual appearance is subjective.",
    "responsive": "The expected responsive behavior or device coverage needs clarification.",
    "mobile-friendly": "The expected mobile experience needs clarification.",
    "mobile friendly": "The expected mobile experience needs clarification.",
}


def detect_ambiguity(text: str) -> list[Ambiguity]:
    """
    Find vague quality or performance terms in source text.
    Return the exact matched term and its original character offsets.
    """
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    ambiguities = []

    for term, reason in VAGUE_TERMS.items():
        pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"

        for match in re.finditer(pattern, text, re.IGNORECASE):
            ambiguities.append(
                Ambiguity(
                    term=match.group(),
                    start=match.start(),
                    end=match.end(),
                    reason=reason,
                )
            )

    ambiguities.sort(key=lambda item: item.start)

    return ambiguities
