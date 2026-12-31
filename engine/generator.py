
from dataclasses import dataclass
from uuid import uuid4

from engine.rules import RulesEngineResult
from engine.question_ranker import rank_questions


@dataclass(frozen=True)
class GeneratedOutputs:
    brief: dict
    checklist: list
    findings: list
    ambiguities: list
    missing_decisions: list
    contradictions: list
    notice: str | None = None
    questions: dict | None = None


def generate_outputs(result: RulesEngineResult) -> GeneratedOutputs:
    if not isinstance(result, RulesEngineResult):
        raise TypeError("Input must be a RulesEngineResult.")

    confirmed = []
    unclear = []

    for item in result.findings:
        finding = item.finding

        entry = {
            "category": finding.category,
            "label": finding.label,
            "text": finding.evidence,
            "evidence": {
                "quote": finding.evidence,
                "start": finding.start,
                "end": finding.end,
            },
            "reason": item.classification_reason,
            "status": item.status,
            "origin": finding.origin,
        }

        if item.status == "confirmed":
            confirmed.append(entry)
        else:
            unclear.append(entry)

    brief = {
        "title": "Project Brief",
        "objectives": _get_confirmed_text(confirmed, "objective"),
        "deliverables": _get_confirmed_text(confirmed, "deliverable"),
        "features": _get_confirmed_text(confirmed, "feature"),
        "constraints": _get_confirmed_text(confirmed, "constraint"),
        "deadlines": _get_confirmed_text(confirmed, "deadline"),
        "responsibilities": _get_confirmed_text(
            confirmed, "responsibility"
        ),
        "content": _get_confirmed_text(confirmed, "content"),
        "acceptance_criteria": _get_confirmed_text(
            confirmed, "acceptance_criteria"
        ),
        "unclear_items": [
            {
                "text": item["text"],
                "category": item["category"],
                "reason": item["reason"],
                "status": "To be confirmed",
            }
            for item in unclear
        ],
    }

    checklist = _generate_checklist(confirmed)
    question_ranking = rank_questions(result)

    questions = {
        "top_questions": [
            _question_to_dict(item)
            for item in question_ranking.top_questions
        ],
        "reserve_questions": [
            _question_to_dict(item)
            for item in question_ranking.reserve_questions
        ],
        "all_questions": [
            _question_to_dict(item)
            for item in question_ranking.all_questions
        ],
    }

    notice = None

    if result.rejected_findings:
        notice = (
            "Some candidate findings failed validation "
            "and were excluded from the generated brief."
        )

    if result.notice:
        notice = result.notice

    return GeneratedOutputs(
        brief=brief,
        checklist=checklist,
        findings=confirmed + unclear,
        ambiguities=result.ambiguities,
        missing_decisions=[
            {
                "key": item.key,
                "label": item.label,
                "category": item.category,
                "reason": item.reason,
                "status": item.status,
                "evidence": item.evidence,
                "origin": item.origin,
            }
            for item in result.missing_decisions
        ],
        contradictions=[
            {
                "category": item.category,
                "first_quote": item.first_quote,
                "first_start": item.first_start,
                "first_end": item.first_end,
                "second_quote": item.second_quote,
                "second_start": item.second_start,
                "second_end": item.second_end,
                "reason": item.reason,
                "status": item.status,
                "origin": item.origin,
            }
            for item in result.contradictions
        ],
        notice=notice,
        questions=questions,
    )


def generate_api_response(
    text: str,
    result: RulesEngineResult,
    assisted: bool = False,
) -> dict:
    """
    Convert engine outputs into the BriefReady API response format.
    """

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    if not isinstance(result, RulesEngineResult):
        raise TypeError("Result must be a RulesEngineResult.")

    if not isinstance(assisted, bool):
        raise TypeError("Assisted must be a boolean.")

    outputs = generate_outputs(result)

    findings = []
    finding_ids = {}

    # Confirmed and unclear findings
    for index, item in enumerate(outputs.findings, start=1):
        finding_id = f"finding-{index:03d}"

        finding_ids[
            (item["category"], item["text"], item["status"])
        ] = finding_id

        findings.append({
            "id": finding_id,
            "status": item["status"],
            "category": item["category"],
            "label": item["label"],
            "evidence": item["evidence"],
            "reason": item["reason"],
            "origin": item["origin"],
        })

    # Missing decisions become missing findings
    missing_finding_ids = {}

    for index, item in enumerate(outputs.missing_decisions, start=1):
        missing_id = f"finding-missing-{index:03d}"
        missing_finding_ids[item["key"]] = missing_id

        findings.append({
            "id": missing_id,
            "status": "missing",
            "category": item["category"],
            "label": item["label"],
            "evidence": None,
            "reason": item["reason"],
            "origin": "system",
        })

    # Checklist linked to confirmed source findings
    checklist = []

from dataclasses import dataclass
from uuid import uuid4

from engine.rules import RulesEngineResult
from engine.question_ranker import rank_questions


@dataclass(frozen=True)
class GeneratedOutputs:
    brief: dict
    checklist: list
    findings: list
    ambiguities: list
    missing_decisions: list
    contradictions: list
    notice: str | None = None
    questions: dict | None = None


def generate_outputs(result: RulesEngineResult) -> GeneratedOutputs:
    if not isinstance(result, RulesEngineResult):
        raise TypeError("Input must be a RulesEngineResult.")

    confirmed = []
    unclear = []

    for item in result.findings:
        finding = item.finding

        entry = {
            "category": finding.category,
            "label": finding.label,
            "text": finding.evidence,
            "evidence": {
                "quote": finding.evidence,
                "start": finding.start,
                "end": finding.end,
            },
            "reason": item.classification_reason,
            "status": item.status,
            "origin": finding.origin,
        }

        if item.status == "confirmed":
            confirmed.append(entry)
        else:
            unclear.append(entry)

    brief = {
        "title": "Project Brief",
        "objectives": _get_confirmed_text(confirmed, "objective"),
        "deliverables": _get_confirmed_text(confirmed, "deliverable"),
        "features": _get_confirmed_text(confirmed, "feature"),
        "constraints": _get_confirmed_text(confirmed, "constraint"),
        "deadlines": _get_confirmed_text(confirmed, "deadline"),
        "responsibilities": _get_confirmed_text(
            confirmed, "responsibility"
        ),
        "content": _get_confirmed_text(confirmed, "content"),
        "acceptance_criteria": _get_confirmed_text(
            confirmed, "acceptance_criteria"
        ),
        "unclear_items": [
            {
                "text": item["text"],
                "category": item["category"],
                "reason": item["reason"],
                "status": "To be confirmed",
            }
            for item in unclear
        ],
    }

    checklist = _generate_checklist(confirmed)
    question_ranking = rank_questions(result)

    questions = {
        "top_questions": [
            _question_to_dict(item)
            for item in question_ranking.top_questions
        ],
        "reserve_questions": [
            _question_to_dict(item)
            for item in question_ranking.reserve_questions
        ],
        "all_questions": [
            _question_to_dict(item)
            for item in question_ranking.all_questions
        ],
    }

    notice = None

    if result.rejected_findings:
        notice = (
            "Some candidate findings failed validation "
            "and were excluded from the generated brief."
        )

    if result.notice:
        notice = result.notice

    return GeneratedOutputs(
        brief=brief,
        checklist=checklist,
        findings=confirmed + unclear,
        ambiguities=result.ambiguities,
        missing_decisions=[
            {
                "key": item.key,
                "label": item.label,
                "category": item.category,
                "reason": item.reason,
                "status": item.status,
                "evidence": item.evidence,
                "origin": item.origin,
            }
            for item in result.missing_decisions
        ],
        contradictions=[
            {
                "category": item.category,
                "first_quote": item.first_quote,
                "first_start": item.first_start,
                "first_end": item.first_end,
                "second_quote": item.second_quote,
                "second_start": item.second_start,
                "second_end": item.second_end,
                "reason": item.reason,
                "status": item.status,
                "origin": item.origin,
            }
            for item in result.contradictions
        ],
        notice=notice,
        questions=questions,
    )


def generate_api_response(
    text: str,
    result: RulesEngineResult,
    assisted: bool = False,
) -> dict:
    """
    Convert engine outputs into the BriefReady API response format.
    """

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    if not isinstance(result, RulesEngineResult):
        raise TypeError("Result must be a RulesEngineResult.")

    if not isinstance(assisted, bool):
        raise TypeError("Assisted must be a boolean.")

    outputs = generate_outputs(result)

    findings = []
    finding_ids = {}

    # Confirmed and unclear findings
    for index, item in enumerate(outputs.findings, start=1):
        finding_id = f"finding-{index:03d}"

        finding_ids[
            (item["category"], item["text"], item["status"])
        ] = finding_id

        findings.append({
            "id": finding_id,
            "status": item["status"],
            "category": item["category"],
            "label": item["label"],
            "evidence": item["evidence"],
            "reason": item["reason"],
            "origin": item["origin"],
        })

    # Missing decisions become missing findings
    missing_finding_ids = {}

    for index, item in enumerate(outputs.missing_decisions, start=1):
        missing_id = f"finding-missing-{index:03d}"
        missing_finding_ids[item["key"]] = missing_id

        findings.append({
            "id": missing_id,
            "status": "missing",
            "category": item["category"],
            "label": item["label"],
            "evidence": None,
            "reason": item["reason"],
            "origin": "system",
        })

    # Checklist linked to confirmed source findings
    checklist = []

    for index, item in enumerate(outputs.checklist, start=1):
        source_id = finding_ids.get(
            (item["category"], item["text"], "confirmed")
        )

        checklist.append({
            "id": f"task-{index:03d}",
            "group": _api_checklist_group(
                item["category"], item["text"]
            ),
            "text": item["text"],
            "sourceFindingIds": [source_id] if source_id else [],
            "checked": False,
        })

    # Questions linked to missing-decision findings
    questions = []

    if outputs.questions:
        for item in outputs.questions["top_questions"]:
            related_ids = [
                missing_finding_ids[key]
                for key in item["related_keys"]
                if key in missing_finding_ids
            ]

            questions.append({
                "id": item["id"],
                "text": item["question"],
                "priority": item["priority"].lower(),
                "findingIds": related_ids,
            })

    # API brief
    brief = {
        "projectOverview": _build_project_overview(
            text, outputs.brief
        ),
        "objectives": outputs.brief["objectives"],
        "deliverables": outputs.brief["deliverables"],
        "constraints": outputs.brief["constraints"],
        "deadline": (
            outputs.brief["deadlines"][0]
            if outputs.brief["deadlines"]
            else None
        ),
        "responsibilities": outputs.brief["responsibilities"],
        "acceptanceCriteria": outputs.brief["acceptance_criteria"],
    }

    return {
        "analysisId": f"analysis-{uuid4().hex[:12]}",
        "mode": (
            "assisted"
            if assisted and result.notice is None
            else "rules_only"
        ),
        "projectType": _detect_project_type(text),
        "findings": findings,
        "brief": brief,
        "checklist": checklist,
        "questions": questions,
        "notice": outputs.notice,
    }


def _build_project_overview(text, brief):
    """
    Use a confirmed objective when available.
    Otherwise, use the client's original request as the overview.
    This avoids inventing an objective or returning 'To be confirmed'
    when the request already describes the project.
    """

    objectives = brief.get("objectives", [])

    if objectives:
        return objectives[0]

    cleaned_text = " ".join(text.split())

    if cleaned_text:
        return cleaned_text

    return "Project overview to be confirmed"


def _detect_project_type(text):
    lowered = text.lower()

    if "website" in lowered or "web site" in lowered:
        return "website"

    if "mobile app" in lowered or "mobile application" in lowered:
        return "mobile_app"

    if "desktop application" in lowered:
        return "desktop_application"

    return "unknown"


def _api_checklist_group(category, text=""):
    """
    Put individual website pages under Pages.
    Keep the main website deliverable under Delivery.
    """

    page_names = {
        "homepage",
        "home page",
        "menu",
        "menu page",
        "contact",
        "contact page",
        "about",
        "about page",
        "services",
        "services page",
        "products",
        "products page",
        "pricing",
        "pricing page",
        "gallery",
        "gallery page",
        "faq",
        "faq page",
        "blog",
        "blog page",
    }

    normalized_text = text.lower().strip()

    if category == "deliverable" and normalized_text in page_names:
        return "Pages"

    groups = {
        "deliverable": "Delivery",
        "feature": "Features",
        "content": "Content",
        "acceptance_criteria": "Decisions",
        "constraint": "Decisions",
    }

    return groups.get(category, "Delivery")


def _question_to_dict(item):
    return {
        "id": item.id,
        "question": item.question,
        "priority": item.priority,
        "score": item.score,
        "related_keys": item.related_keys,
        "reason": item.reason,
        "evidence": item.evidence,
        "origin": item.origin,
    }


def _get_confirmed_text(findings, category):
    return _unique(
        item["text"]
        for item in findings
        if item["category"] == category
    )


def _generate_checklist(findings):
    checklist = []

    checklist_categories = {
        "deliverable": "Deliverables",
        "feature": "Features",
        "content": "Content",
        "acceptance_criteria": "Acceptance criteria",
    }

    seen = set()

    for item in findings:
        category = item["category"]

        if category not in checklist_categories:
            continue

        text = item["text"]
        key = (category, text.lower())

        if key in seen:
            continue

        seen.add(key)

        checklist.append({
            "id": f"{category}-{len(checklist) + 1}",
            "category": category,
            "group": checklist_categories[category],
            "text": text,
            "status": "pending",
            "source_quote": text,
            "source_start": item["evidence"]["start"],
            "source_end": item["evidence"]["end"],
        })

    return checklist


def _unique(values):
    result = []
    seen = set()

    for value in values:
        key = value.lower().strip()

        if key not in seen:
            seen.add(key)
            result.append(value)

    return result

