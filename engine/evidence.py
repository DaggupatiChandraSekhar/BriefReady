
from dataclasses import dataclass

from engine.extractor import CandidateFinding


@dataclass(frozen=True)
class EvidenceResult:
    """Result of validating a finding's source evidence."""

    valid: bool
    message: str


def validate_evidence(
    source_text: str,
    finding: CandidateFinding,
) -> EvidenceResult:
    """
    Validate a finding against the original client request.

    Checks:
    - Source text is a string.
    - Evidence is present.
    - Offsets are valid integers.
    - Offsets are within source boundaries.
    - Start offset is before end offset.
    - Source slice exactly matches the evidence quote.

    Does not determine whether the requirement is confirmed,
    unclear, or missing.
    """

    if not isinstance(source_text, str):
        return EvidenceResult(
            valid=False,
            message="Source text must be a string.",
        )

    if not isinstance(finding, CandidateFinding):
        return EvidenceResult(
            valid=False,
            message="Finding has an invalid data type.",
        )

    if not isinstance(finding.evidence, str) or not finding.evidence.strip():
        return EvidenceResult(
            valid=False,
            message="Evidence quote is empty.",
        )

    if (
        not isinstance(finding.start, int)
        or isinstance(finding.start, bool)
        or not isinstance(finding.end, int)
        or isinstance(finding.end, bool)
    ):
        return EvidenceResult(
            valid=False,
            message="Evidence offsets must be integers.",
        )

    if finding.start < 0 or finding.end < 0:
        return EvidenceResult(
            valid=False,
            message="Evidence offsets cannot be negative.",
        )

    if finding.start >= finding.end:
        return EvidenceResult(
            valid=False,
            message="Evidence start must be before evidence end.",
        )

    if finding.end > len(source_text):
        return EvidenceResult(
            valid=False,
            message="Evidence offsets exceed source text length.",
        )

    actual_quote = source_text[finding.start:finding.end]

    if actual_quote != finding.evidence:
        return EvidenceResult(
            valid=False,
            message="Evidence does not match the original source text.",
        )

    return EvidenceResult(
        valid=True,
        message="Evidence verified successfully.",
    )


def filter_valid_findings(
    source_text: str,
    findings: list[CandidateFinding],
) -> list[CandidateFinding]:
    """
    Return only findings whose evidence is valid.

    Invalid findings are excluded so they cannot continue into
    classification or generation.
    """

    valid_findings = []

    for finding in findings:
        result = validate_evidence(source_text, finding)

        if result.valid:
            valid_findings.append(finding)

    return valid_findings
