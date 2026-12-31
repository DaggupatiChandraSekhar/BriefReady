
from dataclasses import dataclass, asdict

from engine.extractor import extract_candidates
from engine.classifier import (
    classify_candidates,
    ClassifiedFinding,
)
from engine.ambiguity import detect_ambiguity
from engine.decision_catalog import detect_missing_decisions
from engine.contradiction import detect_contradictions
from engine.validator import validate_finding
from engine.llm_client import suggest_findings


@dataclass(frozen=True)
class RulesEngineResult:
    findings: list
    ambiguities: list
    missing_decisions: list
    contradictions: list
    rejected_findings: list
    notice: str | None = None


def run_rules(text: str, assisted: bool = False) -> RulesEngineResult:
    """
    Run BriefReady's rule-based NLP analysis.

    Args:
        text: Original client project request.
        assisted: Enable optional LLM-assisted suggestions.

    Returns:
        RulesEngineResult containing validated findings,
        ambiguities, missing decisions, contradictions,
        rejected findings, and an optional notice.

    Raises:
        TypeError: If text is not a string or assisted is not boolean.
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not isinstance(assisted, bool):
        raise TypeError("Assisted must be a boolean.")

    if not text.strip():
        return RulesEngineResult(
            findings=[],
            ambiguities=[],
            missing_decisions=[],
            contradictions=[],
            rejected_findings=[],
            notice=None,
        )

    # 1. Extract candidate requirements using Python rules.
    candidates = extract_candidates(text)

    # 2. Classify extracted candidates.
    classified = classify_candidates(candidates)

    # 3. Detect ambiguity in the original request.
    ambiguities = detect_ambiguity(text)

    # 4. Detect project decisions that were not specified.
    missing_decisions = detect_missing_decisions(text)

    # 5. Detect contradictions between requirements.
    contradictions = detect_contradictions(text)

    # 6. Downgrade findings involved in conflicting deadlines.
    deadline_conflict_spans = []

    for contradiction in contradictions:
        if contradiction.category == "deadline":
            deadline_conflict_spans.extend(
                [
                    (
                        contradiction.first_start,
                        contradiction.first_end,
                    ),
                    (
                        contradiction.second_start,
                        contradiction.second_end,
                    ),
                ]
            )

    adjusted_classified = []

    for item in classified:
        finding = item.finding

        overlaps_conflict = any(
            finding.start < conflict_end
            and finding.end > conflict_start
            for conflict_start, conflict_end
            in deadline_conflict_spans
        )

        if overlaps_conflict:
            adjusted_classified.append(
                ClassifiedFinding(
                    finding=finding,
                    status="unclear",
                    classification_reason=(
                        "This deadline is part of conflicting "
                        "timeframe alternatives in the request. "
                        "The intended deadline needs clarification."
                    ),
                )
            )
        else:
            adjusted_classified.append(item)

    classified = adjusted_classified

    # 7. Validate rule-based findings against the source.
    validated_findings = []
    rejected_findings = []

    for item in classified:
        result = validate_finding(
            text,
            item.finding,
            status=item.status,
        )

        if result.valid:
            validated_findings.append(item)
        else:
            rejected_findings.append(
                {
                    "finding": item.finding,
                    "reason": result.message,
                }
            )

    # 8. Optionally request additional LLM suggestions.
    notice = None

    if assisted:
        llm_result = suggest_findings(text)

        notice = llm_result.notice

        if llm_result.success:
            for suggestion in llm_result.suggestions:

                # Validate every AI suggestion against the
                # original source before accepting it.
                result = validate_finding(
                    text,
                    suggestion,
                    status="unclear",
                )

                if not result.valid:
                    rejected_findings.append(
                        {
                            "finding": suggestion,
                            "reason": result.message,
                        }
                    )
                    continue

                # Avoid adding an identical finding twice.
                duplicate = any(
                    existing.finding.category
                    == suggestion.category
                    and existing.finding.evidence
                    == suggestion.evidence
                    and existing.finding.label
                    == suggestion.label
                    for existing in validated_findings
                )

                if duplicate:
                    continue

                validated_findings.append(
                    ClassifiedFinding(
                        finding=suggestion,
                        status="unclear",
                        classification_reason=(
                            "Optional AI-assisted suggestion; "
                            "requires user review."
                        ),
                    )
                )

    # 9. Return the combined analysis.
    return RulesEngineResult(
        findings=validated_findings,
        ambiguities=ambiguities,
        missing_decisions=missing_decisions,
        contradictions=contradictions,
        rejected_findings=rejected_findings,
        notice=notice,
    )


def analyze_request(text: str, assisted: bool = False) -> dict:
    """
    Unified public entry point for the BriefReady NLP engine.

    Args:
        text: Original client project request.
        assisted: Enable optional Gemini-assisted analysis.

    Returns:
        Dictionary containing brief, checklist, findings,
        ambiguities, missing decisions, contradictions,
        notice, and clarification questions.

    Raises:
        TypeError: If text is not a string or assisted is not boolean.
        ValueError: If text exceeds the 10000 character limit.
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not isinstance(assisted, bool):
        raise TypeError("assisted must be a boolean.")

    if len(text) > 10000:
        raise ValueError("Input text exceeds the 10000 character limit.")

    from engine.generator import generate_outputs

    result = run_rules(text, assisted=assisted)

    outputs = generate_outputs(result)

    return asdict(outputs)
def analyze_request(text: str, assisted: bool = False) -> dict:
    """Unified public entry point for BriefReady AI/NLP engine."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not isinstance(assisted, bool):
        raise TypeError("Assisted must be a boolean.")

    if len(text) > 10000:
        raise ValueError("Input must not exceed 10000 characters.")

    from engine.generator import generate_api_response

    result = run_rules(text, assisted=assisted)

    return generate_api_response(
        text=text,
        result=result,
        assisted=assisted,
    )