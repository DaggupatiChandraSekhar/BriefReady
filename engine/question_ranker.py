
from dataclasses import dataclass

from engine.rules import RulesEngineResult


@dataclass(frozen=True)
class RankedQuestion:
    id: str
    question: str
    priority: str
    score: int
    related_keys: list
    reason: str
    evidence: list
    origin: str = "rule"


@dataclass(frozen=True)
class QuestionRanking:
    top_questions: list
    reserve_questions: list
    all_questions: list


QUESTION_TEMPLATES = {
    "objective": "What is the main goal this project should achieve?",
    "target_audience": "Who is the intended target audience or user group?",
    "deliverables": "What exact deliverables should be included in the final project?",
    "deadline": "What is the expected project deadline or delivery timeframe?",
    "budget": "What budget or spending limit should we plan around?",
    "responsibilities": "Which content, assets, and tasks will the client provide, and which are the developer's responsibility?",
    "acceptance_criteria": "What specific conditions must be met for you to consider the project complete?",
    "approver": "Who will review and give final approval for the project?",
    "support": "What maintenance or support is expected after project delivery?",
    "website_pages": "Which pages should the website include?",
    "website_features": "Which features and user actions must the website support?",
    "hosting_domain": "Who will provide and manage the domain, hosting, and deployment?",
    "supported_devices": "Which devices and screen sizes must the website support?",
    "mobile_platforms": "Which mobile platforms must the application support?",
    "accounts": "Does the application need user accounts, login, or registration? What access rules should apply?",
    "data": "What data must the application collect, store, or use, and where will it come from?",
    "publishing": "Where and how should the application or project be published?",
    "booking_availability": "How should users view and select available booking or appointment slots?",
    "payment_rules": "Which payment methods and payment handling rules are required?",
    "cancellations": "What cancellation, refund, or rescheduling rules should apply?",
    "reminders": "Which reminders or notifications are required, and how should they be sent?",
}


CATEGORY_SCORES = {
    "scope": 6,
    "cost": 5,
    "timeline": 5,
    "functionality": 5,
    "delivery": 4,
    "technical": 3,
}


DECISION_CATEGORY_MAP = {
    "objective": "scope",
    "target_audience": "scope",
    "deliverables": "scope",
    "website_pages": "scope",
    "website_features": "functionality",
    "booking_availability": "functionality",
    "payment_rules": "functionality",
    "cancellations": "functionality",
    "reminders": "functionality",
    "deadline": "timeline",
    "budget": "cost",
    "responsibilities": "delivery",
    "acceptance_criteria": "delivery",
    "approver": "delivery",
    "support": "delivery",
    "hosting_domain": "technical",
    "supported_devices": "technical",
    "mobile_platforms": "technical",
    "accounts": "technical",
    "data": "technical",
    "publishing": "delivery",
}


def rank_questions(result: RulesEngineResult, limit: int = 7) -> QuestionRanking:
    if not isinstance(result, RulesEngineResult):
        raise TypeError("Input must be a RulesEngineResult.")

    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("Limit must be a positive integer.")

    questions = []

    # Missing decision questions.
    for decision in result.missing_decisions:
        key = decision.key

        template = QUESTION_TEMPLATES.get(key)

        if not template:
            continue

        # Avoid asking generic questions when the request
        # already contains a related explicit requirement.
        if _should_skip_missing_decision(key, result):
            continue

        category = DECISION_CATEGORY_MAP.get(
            key,
            decision.category,
        )

        score = CATEGORY_SCORES.get(category, 1)

        questions.append(
            RankedQuestion(
                id=f"missing-{key}",
                question=template,
                priority=_priority(score),
                score=score,
                related_keys=[key],
                reason=decision.reason,
                evidence=[],
            )
        )

    # Unclear findings.
    for item in result.findings:
        if item.status != "unclear":
            continue

        finding = item.finding

        # If an unclear deadline was detected, it already provides
        # a specific clarification. Avoid a second generic deadline
        # question for the same unresolved timeframe.
        if finding.category == "deadline":
            questions = [
                question
                for question in questions
                if question.id != "missing-deadline"
            ]

        score = _unclear_score(finding.category)

        questions.append(
            RankedQuestion(
                id=f"unclear-{finding.start}-{finding.category}",
                question=(
                    "What specific meaning or measurable criteria "
                    "should apply to this requirement: "
                    f"'{finding.evidence}'?"
                ),
                priority=_priority(score),
                score=score,
                related_keys=[finding.category],
                reason=item.classification_reason,
                evidence=[finding.evidence],
            )
        )

    # Contradictions are always high priority.
    for index, conflict in enumerate(result.contradictions, start=1):
        questions.append(
            RankedQuestion(
                id=f"conflict-{index}",
                question=(
                    "Which requirement should take precedence, or how "
                    "should these two requirements be reconciled: "
                    f"'{conflict.first_quote}' and "
                    f"'{conflict.second_quote}'?"
                ),
                priority="High",
                score=6,
                related_keys=[conflict.category],
                reason=conflict.reason,
                evidence=[
                    conflict.first_quote,
                    conflict.second_quote,
                ],
            )
        )

    questions = _deduplicate_questions(questions)

    # Stable sorting: score descending, original order for ties.
    questions = sorted(
        enumerate(questions),
        key=lambda pair: (-pair[1].score, pair[0]),
    )

    ordered_questions = [item for _, item in questions]

    top_questions = ordered_questions[:limit]
    reserve_questions = ordered_questions[limit:]

    # If no unresolved decisions exist, ask for scope confirmation.
    if not ordered_questions:
        fallback = RankedQuestion(
            id="scope-confirmation",
            question=(
                "Is the stated project scope and list of deliverables "
                "complete, or are any requirements missing?"
            ),
            priority="Medium",
            score=4,
            related_keys=["scope"],
            reason="No unresolved decisions were detected. Confirm project scope.",
            evidence=[],
        )

        top_questions = [fallback]
        ordered_questions = [fallback]

    return QuestionRanking(
        top_questions=top_questions,
        reserve_questions=reserve_questions,
        all_questions=ordered_questions,
    )


def _should_skip_missing_decision(key, result):
    findings = result.findings

    # A concrete feature has already been identified.
    # Avoid repeating a broad feature-discovery question.
    if key == "website_features":
        return any(
            item.finding.category == "feature"
            and item.status == "confirmed"
            for item in findings
        )

    # If specific page requirements were already extracted,
    # don't ask the generic page-list question.
    if key == "website_pages":
        page_terms = (
            "homepage",
            "home page",
            "menu page",
            "contact page",
            "about page",
            "services page",
            "products page",
            "pricing page",
            "gallery",
            "faq",
            "blog",
        )

        return any(
            item.finding.category == "deliverable"
            and any(
                term in item.finding.label.lower()
                or term in item.finding.evidence.lower()
                for term in page_terms
            )
            for item in findings
        )

    # A vague deadline finding already has its own clarification.
    if key == "deadline":
        return any(
            item.finding.category == "deadline"
            and item.status == "unclear"
            for item in findings
        )

    return False


def _priority(score):
    if score >= 6:
        return "High"

    if score >= 4:
        return "Medium"

    return "Low"


def _unclear_score(category):
    category = DECISION_CATEGORY_MAP.get(category, category)

    return CATEGORY_SCORES.get(category, 2)


def _deduplicate_questions(questions):
    unique = []
    seen = set()

    for question in questions:
        normalized = question.question.lower().strip()

        if normalized in seen:
            continue

        seen.add(normalized)
        unique.append(question)

    return unique
