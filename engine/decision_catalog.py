
import re
from dataclasses import dataclass


@dataclass
class MissingDecision:
    key: str
    label: str
    category: str
    reason: str
    status: str = "missing"
    evidence: str = "Not stated"
    origin: str = "rule"


DECISION_CATALOG = [
    MissingDecision("objective", "Project objective", "scope",
                    "What is the main goal of this project?"),
    MissingDecision("target_audience", "Target audience", "scope",
                    "Who will use or benefit from the product?"),
    MissingDecision("deliverables", "Project deliverables", "scope",
                    "What exactly must be delivered?"),
    MissingDecision("deadline", "Project deadline", "timeline",
                    "When must the project be completed?"),
    MissingDecision("budget", "Project budget", "cost",
                    "What budget has been allocated?"),
    MissingDecision("responsibilities", "Responsibilities", "delivery",
                    "Who will provide content, assets, and other required materials?"),
    MissingDecision("acceptance_criteria", "Acceptance criteria", "scope",
                    "How will the completed project be evaluated and approved?"),
    MissingDecision("approver", "Final approver", "delivery",
                    "Who will review and approve the final result?"),
    MissingDecision("support", "Post-delivery support", "delivery",
                    "Is maintenance or support required after delivery?"),
    MissingDecision("website_pages", "Website pages", "scope",
                    "Which pages or sections should the website contain?"),
    MissingDecision("website_features", "Website features", "functionality",
                    "Which features and interactions are required?"),
    MissingDecision("hosting_domain", "Hosting and domain", "delivery",
                    "Who will handle hosting and domain setup?"),
    MissingDecision("supported_devices", "Supported devices", "functionality",
                    "Which devices and screen sizes must the website support?"),
    MissingDecision("mobile_platforms", "Mobile platforms", "scope",
                    "Should the mobile app support Android, iOS, or both?"),
    MissingDecision("accounts", "User accounts", "functionality",
                    "Are user accounts, login, or authentication required?"),
    MissingDecision("data", "Data requirements", "functionality",
                    "What data must the application store or process?"),
    MissingDecision("publishing", "App publishing", "delivery",
                    "Who will handle app store publishing and deployment?"),
    MissingDecision("booking_availability", "Booking availability", "functionality",
                    "How should availability, schedules, and booking slots work?"),
    MissingDecision("payment_rules", "Payment rules", "cost",
                    "Are payments required, and which payment methods or rules apply?"),
    MissingDecision("cancellations", "Cancellation rules", "functionality",
                    "What cancellation or rescheduling rules should apply?"),
    MissingDecision("reminders", "Booking reminders", "functionality",
                    "Are booking confirmations or reminders required?"),
]


UNDECIDED_PATTERN = re.compile(
    r"\b(not decided|not yet decided|undecided|still deciding|"
    r"to be decided|not confirmed|yet to be determined|not sure)\b",
    re.IGNORECASE,
)


NEGATION_PATTERN = re.compile(
    r"\b(do not|don't|does not|doesn't|did not|didn't|will not|"
    r"won't|must not|should not|shouldn't|exclude|excluded|without|no)\b",
    re.IGNORECASE,
)


def detect_missing_decisions(text):
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    text_lower = text.lower()
    project_types = _detect_project_types(text_lower)

    missing = []

    for decision in DECISION_CATALOG:
        if not _is_relevant(decision.key, project_types):
            continue

        if not _has_mention(decision.key, text_lower):
            missing.append(decision)

    return missing


def _detect_project_types(text):
    project_types = set()

    if re.search(r"\b(booking|appointment|reservation)\b", text):
        project_types.add("booking")

    if re.search(
        r"\b(android|ios|iphone|mobile app|mobile application)\b",
        text,
    ):
        project_types.add("mobile")

    if re.search(
        r"\b(website|web app|web application|webpage|web page)\b",
        text,
    ):
        project_types.add("website")

    if not project_types:
        project_types.add("general")

    return project_types


def _is_relevant(key, project_types):
    if key == "payment_rules":
        return bool(project_types & {"website", "booking"})

    website_keys = {
        "website_pages",
        "website_features",
        "hosting_domain",
        "supported_devices",
    }

    mobile_keys = {
        "mobile_platforms",
        "accounts",
        "data",
        "publishing",
    }

    booking_keys = {
        "booking_availability",
        "cancellations",
        "reminders",
    }

    if key in website_keys:
        return "website" in project_types

    if key in mobile_keys:
        return "mobile" in project_types

    if key in booking_keys:
        return "booking" in project_types

    return True


def _has_mention(key, text):
    patterns = {
        "objective": [
            r"\b(build|create|develop|make|design|launch)\b",
            r"\b(need|want|looking for|require)\b.{0,60}"
            r"\b(website|web app|web application|mobile app|application)\b",
            r"\b(website|web app|web application|mobile app|application)\b"
            r".{0,50}\b(for|to help|to support)\b",
        ],
        "target_audience": [
            r"\b(for|targeting|audience|customers|users)\b",
        ],
        "deliverables": [
            r"\b(website|web app|mobile app|application|prototype|dashboard)\b",
        ],
        "deadline": [
            r"\b(by|before|within|deadline|launch date|due date|"
            r"next week|next month|days|weeks|months|quickly|urgently|"
            r"as soon as possible|immediately|right away|soon)\b",
        ],
        "budget": [
            r"\b(budget|cost|price|₹|\$|usd|inr|dollars)\b",
        ],
        "responsibilities": [
            r"\b(client will|we will|i will|they will|"
            r"provide|supply|responsible for)\b",
        ],
        "acceptance_criteria": [
            r"\b(acceptance criteria|approved when|"
            r"success criteria|must pass|definition of done)\b",
        ],
        "approver": [
            r"\b(approve|approval|reviewer|approver|sign off)\b",
        ],
        "support": [
            r"\b(maintenance|support|updates|bug fixes|warranty)\b",
        ],
        "website_pages": [
            r"\b(home page|homepage|about page|contact page|"
            r"product page|pages|sections)\b",
        ],
        "website_features": [
            r"\b(search|login|sign up|signup|checkout|online ordering|"
            r"booking|cart|registration|filtering|user account|"
            r"gallery|dashboard|reporting)\b",
            r"\b(order|orders|ordering|purchase|buy)\b.{0,40}"
            r"\b(online|through the website|on the website)\b",
            r"\b(online|through the website|on the website)\b"
            r".{0,40}\b(order|orders|ordering|purchase|buy)\b",
            r"\b(view|display|show)\b.{0,30}\b(cakes|products|items)\b",
            r"\b(check|view|see|display|show)\b.{0,30}\b(prices|pricing)\b",
            r"\b(track|tracking)\b.{0,30}\b(orders|order)\b",
        ],
        "hosting_domain": [
            r"\b(hosting|domain|server|deployment|deploy)\b",
        ],
        "supported_devices": [
            r"\b(desktop|mobile|tablet|responsive|devices|screen sizes)\b",
        ],
        "mobile_platforms": [
            r"\b(android|ios|iphone|both platforms)\b",
        ],
        "accounts": [
            r"\b(user accounts|login|authentication|sign in|"
            r"signup|register users)\b",
        ],
        "data": [
            r"\b(database|store data|data storage|records|"
            r"information|data processing)\b",
        ],
        "publishing": [
            r"\b(app store|play store|publishing|publish|deployment|release)\b",
        ],
        "booking_availability": [
            r"\b(availability|time slots|schedule|scheduling|"
            r"booking calendar|available dates)\b",
        ],
        "payment_rules": [
            r"\b(payment|payments|payment methods|payment gateway|"
            r"online payment|cash on delivery|refund|deposit|upi)\b",
            r"\b(pay|payment|payments)\b.{0,30}"
            r"\b(upi|cash|card|online)\b",
            r"\b(upi|cash|card|online)\b.{0,30}"
            r"\b(pay|payment|payments)\b",
        ],
        "cancellations": [
            r"\b(cancel|cancellation|reschedule|rescheduling)\b",
        ],
        "reminders": [
            r"\b(reminder|reminders|notification|notifications|"
            r"confirmation email|confirmation message)\b",
        ],
    }

    decision_patterns = patterns.get(key, [])

    for pattern in decision_patterns:
        matches = list(re.finditer(pattern, text))

        for match in matches:
            sentence = _get_sentence(text, match.start(), match.end())

            if UNDECIDED_PATTERN.search(sentence):
                return False

            if NEGATION_PATTERN.search(sentence):
                return True

            return True

    return False


def _get_sentence(text, start, end):
    left = max(
        text.rfind(".", 0, start),
        text.rfind("!", 0, start),
        text.rfind("?", 0, start),
        text.rfind("\n", 0, start),
    )

    right_candidates = [
        text.find(".", end),
        text.find("!", end),
        text.find("?", end),
        text.find("\n", end),
    ]

    right_candidates = [
        position for position in right_candidates
        if position != -1
    ]

    right = min(right_candidates) if right_candidates else len(text)

    return text[left + 1:right].strip()
