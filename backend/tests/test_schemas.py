"""
BriefReady Schema Validation Tests
"""

import pytest
from pydantic import ValidationError

from backend.schemas.models import (
    AnalysisRequest,
    Evidence,
    Finding,
    AnalysisResponse,
)


def test_analysis_request_defaults():
    request = AnalysisRequest(
        text="I need a bakery website."
    )

    assert request.text == "I need a bakery website."
    assert request.assisted is False


def test_analysis_request_accepts_assisted_mode():
    request = AnalysisRequest(
        text="Build a website.",
        assisted=True,
    )

    assert request.assisted is True


def test_evidence_valid_offsets():
    evidence = Evidence(
        quote="homepage",
        start=10,
        end=18,
    )

    assert evidence.quote == "homepage"
    assert evidence.end - evidence.start == len(evidence.quote)


def test_evidence_rejects_invalid_offsets():
    with pytest.raises(ValidationError):
        Evidence(
            quote="homepage",
            start=10,
            end=17,
        )


def test_missing_finding_requires_null_evidence():
    finding = Finding(
        id="finding-001",
        status="missing",
        category="deadline",
        label="Project deadline",
        evidence=None,
        reason="No deadline was provided.",
        origin="system",
    )

    assert finding.status == "missing"
    assert finding.evidence is None


def test_missing_finding_rejects_evidence():
    with pytest.raises(ValidationError):
        Finding(
            id="finding-001",
            status="missing",
            category="deadline",
            label="Project deadline",
            evidence={
                "quote": "next week",
                "start": 0,
                "end": 10,
            },
            reason="No deadline was provided.",
            origin="system",
        )


def test_confirmed_finding_requires_evidence():
    with pytest.raises(ValidationError):
        Finding(
            id="finding-002",
            status="confirmed",
            category="page",
            label="Homepage",
            evidence=None,
            reason="The client requested a homepage.",
            origin="rule",
        )


def test_analysis_response_uses_camel_case():
    response = AnalysisResponse(
        analysis_id="analysis-001",
        mode="rules_only",
        project_type="website",
        brief={
            "project_overview": "A bakery website.",
        },
    )

    data = response.model_dump(by_alias=True)

    assert "analysisId" in data
    assert "projectType" in data
    assert "projectOverview" in data["brief"]