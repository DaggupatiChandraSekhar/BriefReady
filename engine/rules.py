
from dataclasses import dataclass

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
    """Run BriefReady's rule-based NLP analysis with optional AI assistance."""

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

    # 1. Extract and classify requirements.
    candidates = extract_candidates(text)
    classified = classify_candidates(candidates)

    # 2. Remove redundant acceptance criteria overlapping features.
    feature_findings = [
        item.finding
        for item in classified
        if item.finding.category == "feature"
    ]

    classified = [
        item
        for item in classified
        if not (
            item.finding.category == "acceptance_criteria"
            and any(
                item.finding.start < feature.end
                and item.finding.end > feature.start
                for feature in feature_findings
            )
        )
    ]

    # 3. Detect ambiguities, missing decisions and contradictions.
    ambiguities = detect_ambiguity(text)
    missing_decisions = detect_missing_decisions(text)
    contradictions = detect_contradictions(text)

    # 4. Downgrade findings involved in conflicting deadlines.
    deadline_conflict_spans = []

    for contradiction in contradictions:
        if contradiction.category == "deadline":
            deadline_conflict_spans.extend([
                (
                    contradiction.first_start,
                    contradiction.first_end,
                ),
                (
                    contradiction.second_start,
                    contradiction.second_end,
                ),
            ])

    adjusted_classified = []

    for item in classified:
        finding = item.finding

        overlaps_conflict = any(
            finding.start < conflict_end
            and finding.end > conflict_start
            for conflict_start, conflict_end in deadline_conflict_spans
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

    # 5. Validate rule-based findings.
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
            rejected_findings.append({
                "finding": item.finding,
                "reason": result.message,
            })

    # 6. Optional AI-assisted suggestions.
    notice = None

    if assisted:
        llm_result = suggest_findings(text)
        notice = llm_result.notice

        if llm_result.success:
            for suggestion in llm_result.suggestions:

                # Safely skip duplicate suggestions.
                duplicate = any(
                    isinstance(existing, ClassifiedFinding)
                    and existing.finding.category == suggestion.category
                    and (
                        existing.finding.evidence.strip().lower()
                        == suggestion.evidence.strip().lower()
                        or existing.finding.label.strip().lower()
                        == suggestion.label.strip().lower()
                    )
                    for existing in validated_findings
                )

                if duplicate:
                    continue

                # Validate AI evidence against the original request.
                result = validate_finding(
                    text,
                    suggestion,
                    status="unclear",
                )

                if not result.valid:
                    rejected_findings.append({
                        "finding": suggestion,
                        "reason": result.message,
                    })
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

    # 7. Return combined results.
    return RulesEngineResult(
        findings=validated_findings,
        ambiguities=ambiguities,
        missing_decisions=missing_decisions,
        contradictions=contradictions,
        rejected_findings=rejected_findings,
        notice=notice,
    )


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
