
import json
import os
import urllib.request
import urllib.error
from dataclasses import dataclass

from dotenv import load_dotenv


# Load environment variables from the project's .env file
load_dotenv()


@dataclass(frozen=True)
class LLMResult:
    suggestions: list
    enabled: bool
    success: bool
    notice: str | None = None


def is_llm_configured() -> bool:
    return bool(
        os.getenv("LLM_API_KEY")
        and os.getenv("LLM_MODEL")
    )


def suggest_findings(text: str, timeout: int = 60) -> LLMResult:
    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        return LLMResult([], False, True)

    if len(text) > 10000:
        raise ValueError("Input text exceeds the 10000 character limit.")

    if not is_llm_configured():
        return LLMResult(
            suggestions=[],
            enabled=False,
            success=True,
            notice="LLM is not configured. Rules-only analysis was used.",
        )

    api_key = os.getenv("LLM_API_KEY")
    model = os.getenv("LLM_MODEL")

    api_url = (
        "https://generativelanguage.googleapis.com/"
        f"v1beta/models/{model}:generateContent"
    )

    prompt = (
        "Analyze the client's project request for additional requirements "
        "that a rule-based extractor may miss.\n\n"
        "Return valid JSON only using this schema:\n"
        '{"findings":[{"category":"objective|deliverable|feature|'
        'constraint|deadline|responsibility|content|acceptance_criteria",'
        '"label":"short label","evidence":"exact quote from source",'
        '"reason":"why this requirement matters"}]}\n\n'
        "The response must be a JSON object containing a findings array. "
        "Never invent facts, dates, people, features, technologies, "
        "or requirements. Every finding must contain an exact quote "
        "from the original request. If uncertain, omit it. "
        "Return no markdown.\n\n"
        "CLIENT REQUEST:\n"
        f"{text}"
    )

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0,
            "responseMimeType": "application/json",
        },
    }

    request = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=timeout,
        ) as response:
            raw_response = response.read().decode("utf-8")

        response_data = json.loads(raw_response)

        content = (
            response_data["candidates"][0]
            ["content"]["parts"][0]["text"]
        )

        parsed = json.loads(content)

        # Accept both supported response structures:
        # {"findings": [...]} and [...]
        if isinstance(parsed, dict):
            findings = parsed.get("findings", [])
        elif isinstance(parsed, list):
            findings = parsed
        else:
            raise ValueError(
                "LLM output must be a JSON object or findings list."
            )

        if not isinstance(findings, list):
            raise ValueError("LLM findings must be a list.")

        validated = _validate_suggestions(text, findings)

        return LLMResult(
            suggestions=validated,
            enabled=True,
            success=True,
            notice=None,
        )

    except urllib.error.HTTPError as exc:
        error_body = exc.read().decode(
            "utf-8",
            errors="replace",
        )

        return LLMResult(
            suggestions=[],
            enabled=True,
            success=False,
            notice=(
                f"Gemini HTTP error: {exc.code}. "
                f"Details: {error_body[:1000]}"
            ),
        )

    except (
        urllib.error.URLError,
        TimeoutError,
        json.JSONDecodeError,
        KeyError,
        IndexError,
        TypeError,
        ValueError,
    ) as exc:
        return LLMResult(
            suggestions=[],
            enabled=True,
            success=False,
            notice=(
                "LLM analysis failed. Rules-only results are available. "
                f"Failure type: {type(exc).__name__}. "
                f"Details: {exc}"
            ),
        )


def _validate_suggestions(
    source_text: str,
    findings: list,
) -> list:
    allowed_categories = {
        "objective",
        "deliverable",
        "feature",
        "constraint",
        "deadline",
        "responsibility",
        "content",
        "acceptance_criteria",
    }

    validated = []

    for item in findings:
        if not isinstance(item, dict):
            continue

        category = item.get("category")
        label = item.get("label")
        evidence = item.get("evidence")
        reason = item.get("reason")

        if category not in allowed_categories:
            continue

        if not all(
            isinstance(value, str)
            for value in (label, evidence, reason)
        ):
            continue

        if not label.strip() or not evidence.strip() or not reason.strip():
            continue

        start = source_text.find(evidence)

        if start == -1:
            continue

        validated.append(
            {
                "category": category,
                "label": label.strip(),
                "evidence": evidence,
                "start": start,
                "end": start + len(evidence),
                "reason": reason.strip(),
                "origin": "llm",
                "status": "unclear",
            }
        )

    return validated
