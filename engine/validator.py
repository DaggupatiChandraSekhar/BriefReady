
from dataclasses import dataclass

from engine.extractor import CandidateFinding
from engine.evidence import validate_evidence


ALLOWED_CATEGORIES = {
    "objective",
    "deliverable",
    "feature",
    "constraint",
    "deadline",
    "responsibility",
    "content",
    "acceptance_criteria",
}

ALLOWED_STATUSES = {
    "confirmed",
    "unclear",
}


@dataclass(frozen=True)
class ValidationResult:
    valid: bool
    message: str


def validate_finding(
    source_text: str,
    finding: CandidateFinding,
    status: str = "confirmed",
) -> ValidationResult:

    if not isinstance(source_text, str):
        return ValidationResult(False, "Source text must be a string.")

    if not isinstance(finding, CandidateFinding):
        return ValidationResult(False, "Invalid finding object.")

    if finding.category not in ALLOWED_CATEGORIES:
        return ValidationResult(False, "Unknown finding category.")

    if status not in ALLOWED_STATUSES:
        return ValidationResult(False, "Invalid finding status.")

    if not finding.label.strip():
        return ValidationResult(False, "Finding label cannot be empty.")

    if not finding.reason.strip():
        return ValidationResult(False, "Finding reason cannot be empty.")

    evidence_result = validate_evidence(source_text, finding)

    if not evidence_result.valid:
        return ValidationResult(
            False,
            evidence_result.message,
        )

    if status == "confirmed" and finding.origin not in {"rule", "user"}:
        return ValidationResult(
            False,
            "Confirmed findings must have a recognized origin.",
        )

    return ValidationResult(
        True,
        "Finding passed structural and evidence validation.",
    )


def validate_findings(source_text, findings):
    valid_findings = []
    rejected_findings = []

    for finding in findings:
        result = validate_finding(source_text, finding)

        if result.valid:
            valid_findings.append(finding)
        else:
            rejected_findings.append(
                {
                    "finding": finding,
                    "reason": result.message,
                }
            )

    return valid_findings, rejected_findings
