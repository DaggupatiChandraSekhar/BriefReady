import re
from dataclasses import dataclass

from engine.extractor import CandidateFinding


@dataclass(frozen=True)
class ClassifiedFinding:
    """A candidate finding with its certainty classification."""

    finding: CandidateFinding
    status: str
    classification_reason: str


HEDGE_PATTERNS = [
    r"\bshould\b",
    r"\bmaybe\b",
    r"\bperhaps\b",
    r"\bpossibly\b",
    r"\bideally\b",
    r"\bwould like\b",
    r"\bprefer(?:ably)?\b",
    r"\bhopefully\b",
    r"\bif possible\b",
    r"\btry to\b",
    r"\bconsider\b",
    r"\bkind of\b",
    r"\bsort of\b",
]

VAGUE_PATTERNS = [
    r"\bmodern\b",
    r"\bclean\b",
    r"\bprofessional\b",
    r"\bsimple\b",
    r"\beasy to use\b",
    r"\buser[- ]friendly\b",
    r"\bintuitive\b",
    r"\bfast\b",
    r"\bquickly\b",
    r"\basap\b",
    r"\bhigh[- ]quality\b",
    r"\bbeautiful\b",
    r"\battractive\b",
    r"\bresponsive\b",
    r"\bmobile[- ]friendly\b",
]


def classify_finding(finding: CandidateFinding) -> ClassifiedFinding:
    """Classify a requirement without confusing brevity with uncertainty."""

    if not isinstance(finding, CandidateFinding):
        raise TypeError("Expected a CandidateFinding instance.")

    evidence = finding.evidence.strip()

    if not evidence:
        return ClassifiedFinding(
            finding,
            "unclear",
            "Finding has no source wording to assess.",
        )

    hedge = _find_match(evidence, HEDGE_PATTERNS)

    if hedge:
        return ClassifiedFinding(
            finding,
            "unclear",
            f"Source wording contains uncertainty or preference: '{hedge}'.",
        )

    vague = _find_match(evidence, VAGUE_PATTERNS)

    if vague:
        return ClassifiedFinding(
            finding,
            "unclear",
            f"Source contains vague quality wording: '{vague}'. "
            "The intended meaning needs clarification.",
        )

    if _is_explicit_requirement(finding):
        return ClassifiedFinding(
            finding,
            "confirmed",
            "The source explicitly states this requirement. "
            "Any additional details can be clarified separately.",
        )

    return ClassifiedFinding(
        finding,
        "unclear",
        "The source wording does not provide enough detail "
        "to confirm this finding.",
    )


def classify_candidates(
    findings: list[CandidateFinding],
) -> list[ClassifiedFinding]:
    return [classify_finding(item) for item in findings]


def _find_match(text: str, patterns: list[str]) -> str | None:
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group(0)

    return None


def _is_explicit_requirement(finding: CandidateFinding) -> bool:
    """Recognize specific extracted phrases even when short."""

    return finding.category in {
        "deliverable",
        "feature",
        "content",
        "deadline",
        "responsibility",
        "acceptance_criteria",
        "constraint",
    } and bool(finding.label.strip())