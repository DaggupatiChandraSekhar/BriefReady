
import re
from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class CandidateFinding:
    category: str
    label: str
    evidence: str
    start: int
    end: int
    reason: str
    origin: str = "rule"


# Project outputs and application types.
DELIVERABLE_PATTERN = re.compile(
    r"\b("
    r"portfolio|e-commerce|ecommerce|"
    r"website|web\s+site|web\s+app|mobile\s+app|mobile\s+application|"
    r"homepage|home\s+page|landing\s+page|"
    r"product\s+gallery|dashboard|report|prototype|wireframe|"
    r"menu\s+page|contact\s+page|about\s+page|"
    r"services?\s+page|products?\s+page|"
    r"pricing\s+page|gallery\s+page|"
    r"faq\s+page|blog\s+page|"
    r"checkout\s+page|booking\s+page|"
    r"login\s+page|registration\s+page"
    r")\b",
    re.IGNORECASE,
)


PAGE_NAME_PATTERN = re.compile(
    r"\b("
    r"homepage|home\s+page|"
    r"menu|contact|about|services|products|pricing|"
    r"gallery|faq|blog"
    r")\b",
    re.IGNORECASE,
)


# Functional requirements, including bakery and e-commerce features.
FEATURE_PATTERN = re.compile(
    r"\b("
    r"export\s+reports\s+to\s+csv|"
    r"export\s+to\s+csv|"
    r"csv\s+export|"
    r"export\s+reports|"
    r"sales\s+dashboard|"
    r"monthly\s+sales|"

    r"online\s+ordering|"
    r"online\s+order(?:ing)?\s+for\s+"
    r"(?:cakes?|products?|food|items)|"
    r"order\s+(?:cakes?|products?|food|items)\s+online|"
    r"place\s+(?:an?\s+)?orders?\s+online|"

    r"view\s+(?:the\s+)?(?:cakes?|products?|items?)|"
    r"(?:check|view|see|display|show)\s+"
    r"(?:the\s+)?(?:prices?|pricing)|"

    r"pay\s+(?:using|via|through)\s+upi|"
    r"upi\s+payments?|"
    r"track\s+(?:(?:their|customer|customer's)\s+)?orders?|"

    r"appointment\s+booking|"
    r"book\s+appointments|"
    r"email\s+reminders|"
    r"payment\s+processing|"
    r"online\s+payments|"
    r"payment\s+gateway|"
    r"shopping\s+cart|"
    r"checkout|"

    r"user\s+registration|"
    r"user\s+login|"
    r"sign\s*up|"
    r"log\s*in|"
    r"authentication|"
    r"search|"
    r"filters?|"
    r"notifications?|"
    r"reminders?|"
    r"contact\s+form|"
    r"report\s+generation|"
    r"sales\s+reporting|"
    r"ios\s+and\s+android|"
    r"android\s+and\s+ios|"
    r"ios|"
    r"android"
    r"browse\s+(?:the\s+)?(?:cakes?(?:\s+and\s+pastries)?|"
    r"pastries|products?|items?)|"
    r"place\s+(?:an?\s+)?orders?|"
    r"manage\s+(?:the\s+)?products?|"
    r"update\s+(?:the\s+)?prices?|"
    r"view\s+(?:the\s+)?incoming\s+orders?|"
    r"monitor\s+(?:the\s+)?sales|"
    r")\b",
    re.IGNORECASE,
)


CONTENT_PATTERN = re.compile(
    r"\b("
    r"photos?|images?|videos?|"
    r"text|copy|content|"
    r"product\s+descriptions?|"
    r"logos?|branding|"
    r"documents?|"
    r"catalogue|catalog|"
    r"product\s+details"
    r")\b",
    re.IGNORECASE,
)


NUMBER_WORDS = (
    r"(?:"
    r"one|two|three|four|five|six|seven|eight|nine|ten|"
    r"eleven|twelve|thirteen|fourteen|fifteen|"
    r"sixteen|seventeen|eighteen|nineteen|twenty|"
    r"thirty|forty|fifty|sixty|ninety|"
    r"\d+"
    r")"
)


DATE_PHRASE = (
    r"(?:"
    r"tomorrow|today|soon|asap|"
    r"quickly|urgently|"
    r"as\s+soon\s+as\s+possible|"
    r"right\s+away|"
    r"immediately|"
    r"(?:next|this)\s+(?:week|month|year)|"
    r"end\s+of\s+(?:the\s+)?(?:month|week|year)|"
    rf"{NUMBER_WORDS}\s+(?:days?|weeks?|months?|years?)|"
    r"(?:january|february|march|april|may|june|july|"
    r"august|september|october|november|december)"
    r"\s+\d{1,2}(?:st|nd|rd|th)?|"
    r"\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?"
    r")"
)


DEADLINE_PATTERN = re.compile(
    rf"\b("
    rf"(?:maybe|perhaps|possibly|ideally|hopefully|around|"
    rf"approximately)?\s*"
    rf"(?:by|before|within|in|on|at)\s+"
    rf"(?:the\s+)?"
    rf"(?:{DATE_PHRASE})"
    rf"|"
    rf"(?:maybe|perhaps|possibly|ideally|hopefully|around|"
    rf"approximately)?\s*"
    rf"(?:{DATE_PHRASE})"
    rf")",
    re.IGNORECASE,
)


CONTEXT_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("deadline", DEADLINE_PATTERN),

    (
        "responsibility",
        re.compile(
            r"\b("
            r"(?:client|customer|user|team|we|they)\s+"
            r"(?:will|shall|must|can|should|need\s+to)\s+"
            r"(?:provide|supply|deliver|manage|maintain|approve|"
            r"handle|create|write|upload|own|support)"
            r"[^.!?]*"
            r")",
            re.IGNORECASE,
        ),
    ),

        (
        "acceptance_criteria",
        re.compile(
            r"\b("
            r"(?:acceptance|success)\s+criteria\s*[:\-]?\s*[^.!?]*|"
            r"(?:completed|complete|accepted|approved)\s+when\s+[^.!?]*|"
            r"(?:must|needs?\s+to|has\s+to)\s+"
            r"(?:pass|meet|satisfy)\s+[^.!?]*"
            r")",
            re.IGNORECASE,
        ),
    ),

    (
        "constraint",
        re.compile(
            r"\b("
            r"(?:do\s+not|don't|does\s+not|doesn't|"
            r"must\s+not|cannot|can't|without|"
            r"exclude|excluding|not\s+include|"
            r"not\s+support|no\s+need\s+for)"
            r"[^.!?]*"
            r")",
            re.IGNORECASE,
        ),
    ),
]


ACTION_PATTERN = re.compile(
    r"\b("
    r"build|create|develop|design|make|launch|"
    r"produce|deliver|implement"
    r")\b",
    re.IGNORECASE,
)

OBJECTIVE_PATTERN = re.compile(
    r"\b(?:wants?\s+to|needs?\s+to|plans?\s+to|aims?\s+to|"
    r"looking\s+to)\s+"
    r"(?P<action>(?:build|create|develop|design|make|launch|"
    r"implement)\s+[^.!?]+)",
    re.IGNORECASE,
)

def _is_negated(text: str, start: int) -> bool:
    prefix = text[max(0, start - 60):start].lower()

    negation_patterns = [
        r"\bdo\s+not\s+include\b",
        r"\bdon't\s+include\b",
        r"\bdoes\s+not\s+include\b",
        r"\bdoesn't\s+include\b",
        r"\bmust\s+not\s+include\b",
        r"\bnot\s+include\b",
        r"\bexclude\b",
        r"\bexcluding\b",
        r"\bwithout\b",
        r"\bnot\s+support\b",
        r"\bno\s+need\s+for\b",
    ]

    return any(
        re.search(pattern, prefix)
        for pattern in negation_patterns
    )


def _make_finding(
    category: str,
    match: re.Match,
    text: str,
    reason: str,
) -> CandidateFinding:
    start, end = match.span()
    evidence = text[start:end]

    return CandidateFinding(
        category=category,
        label=evidence.strip(),
        evidence=evidence,
        start=start,
        end=end,
        reason=reason,
    )


def _is_redundant_content_responsibility(
    match: re.Match,
    text: str,
) -> bool:
    responsibility_text = match.group(0).lower()

    is_providing_content = re.search(
        r"\b(?:provide|supply)\b",
        responsibility_text,
    )

    if not is_providing_content:
        return False

    start, end = match.span()

    content_matches = [
        content_match
        for content_match in CONTENT_PATTERN.finditer(text)
        if start <= content_match.start()
        and content_match.end() <= end
    ]

    return len(content_matches) > 0


def _extract_from_segment(text: str) -> List[CandidateFinding]:
    findings: List[CandidateFinding] = []
    entity_matches: List[Tuple[int, int]] = []

    # Explicit deliverables and application types.
    for match in DELIVERABLE_PATTERN.finditer(text):
        findings.append(
            _make_finding(
                "deliverable",
                match,
                text,
                "Recognized project deliverable or application type.",
            )
        )
        entity_matches.append(match.span())

    # Individual page names.
    for match in PAGE_NAME_PATTERN.finditer(text):
        covered_by_deliverable = any(
            start <= match.start() and match.end() <= end
            for start, end in entity_matches
        )

        if covered_by_deliverable:
            continue

        findings.append(
            _make_finding(
                "deliverable",
                match,
                text,
                "Recognized website page requirement.",
            )
        )
        entity_matches.append(match.span())

    # Functional features.
    for match in FEATURE_PATTERN.finditer(text):
        if _is_negated(text, match.start()):
            continue

        findings.append(
            _make_finding(
                "feature",
                match,
                text,
                "Recognized functional requirement.",
            )
        )
        entity_matches.append(match.span())

    # Content and asset requirements.
    for match in CONTENT_PATTERN.finditer(text):
        findings.append(
            _make_finding(
                "content",
                match,
                text,
                "Recognized content or asset requirement.",
            )
        )
        entity_matches.append(match.span())

    # Contextual requirements.
    for category, pattern in CONTEXT_PATTERNS:
        for match in pattern.finditer(text):
            if (
                category == "responsibility"
                and _is_redundant_content_responsibility(match, text)
            ):
                continue

            findings.append(
                _make_finding(
                    category,
                    match,
                    text,
                    f"Recognized {category.replace('_', ' ')} context.",
                )
            )

        has_deadline = any(
        finding.category == "deadline"
        for finding in findings
    )

    objective_match = OBJECTIVE_PATTERN.search(text)

    if objective_match:
        action_start, action_end = objective_match.span("action")
        evidence = text[action_start:action_end]

        findings.append(
            CandidateFinding(
                category="objective",
                label=evidence.strip(),
                evidence=evidence,
                start=action_start,
                end=action_end,
                reason="Project objective extracted from the stated goal.",
            )
        )

    elif not entity_matches and not has_deadline and ACTION_PATTERN.search(text):
        findings.append(
            CandidateFinding(
                category="objective",
                label=text.strip(),
                evidence=text,
                start=0,
                end=len(text),
                reason="General project objective inferred from an action statement.",
            )
        )

    return findings

def _deduplicate(
    findings: List[CandidateFinding],
) -> List[CandidateFinding]:
    unique: List[CandidateFinding] = []
    seen = set()

    for finding in findings:
        key = (
            finding.category,
            finding.label.lower(),
            finding.start,
            finding.end,
        )

        if key in seen:
            continue

        seen.add(key)
        unique.append(finding)

    return unique


def extract_candidates(text: str) -> List[CandidateFinding]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    findings = _extract_from_segment(text)

    return _deduplicate(findings)
