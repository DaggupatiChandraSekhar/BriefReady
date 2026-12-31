
"""
BriefReady API Schemas

Defines the shared request and response contract between
the frontend, backend API, and AI/NLP engine.
"""

from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)


# ---------------------------------------------------------
# BASE MODEL
# ---------------------------------------------------------

def to_camel(value: str) -> str:
    """Convert Python snake_case names to JSON camelCase."""
    parts = value.split("_")
    return parts[0] + "".join(
        word.capitalize() for word in parts[1:]
    )


class ContractModel(BaseModel):
    """Common configuration for all API contract models."""

    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )


# ---------------------------------------------------------
# ANALYSIS REQUEST
# ---------------------------------------------------------

class AnalysisRequest(ContractModel):
    """Original client request submitted by the frontend."""

    text: str
    assisted: bool = False


# ---------------------------------------------------------
# EVIDENCE
# ---------------------------------------------------------

class Evidence(ContractModel):
    """A source quotation with original text offsets."""

    quote: str = Field(min_length=1)
    start: int = Field(ge=0)
    end: int = Field(gt=0)

    @model_validator(mode="after")
    def validate_offsets(self):
        if self.end <= self.start:
            raise ValueError("Evidence end must be greater than start.")

        if self.end - self.start != len(self.quote):
            raise ValueError(
                "Evidence offsets must match the quote length."
            )

        return self


# ---------------------------------------------------------
# FINDINGS
# ---------------------------------------------------------

class Finding(ContractModel):
    """One classified project requirement or missing decision."""

    id: str = Field(min_length=1)

    status: Literal[
        "confirmed",
        "unclear",
        "missing",
    ]

    category: str = Field(min_length=1)
    label: str = Field(min_length=1)

    evidence: Evidence | None = None

    reason: str = Field(min_length=1)

    origin: str = Field(min_length=1)

    @model_validator(mode="after")
    def validate_finding_evidence(self):

        if self.status == "missing" and self.evidence is not None:
            raise ValueError(
                "Missing findings must have null evidence."
            )

        if self.status == "confirmed" and self.evidence is None:
            raise ValueError(
                "Confirmed findings must contain source evidence."
            )

        return self


# ---------------------------------------------------------
# GENERATED PROJECT BRIEF
# ---------------------------------------------------------

class ProjectBrief(ContractModel):
    """Structured project brief generated from the request."""

    project_overview: str = ""

    objectives: list[str] = Field(default_factory=list)

    deliverables: list[str] = Field(default_factory=list)

    constraints: list[str] = Field(default_factory=list)

    deadline: str | None = None

    responsibilities: list[str] = Field(default_factory=list)

    acceptance_criteria: list[str] = Field(default_factory=list)


# ---------------------------------------------------------
# CHECKLIST
# ---------------------------------------------------------

class ChecklistItem(ContractModel):
    """One actionable project checklist item."""

    id: str = Field(min_length=1)

    group: Literal[
        "Pages",
        "Features",
        "Content",
        "Assets",
        "Delivery",
        "Decisions",
    ]

    text: str = Field(min_length=1)

    source_finding_ids: list[str] = Field(
        default_factory=list
    )

    checked: bool = False


# ---------------------------------------------------------
# CLARIFICATION QUESTIONS
# ---------------------------------------------------------

class ClarificationQuestion(ContractModel):
    """A question used to resolve project uncertainty."""

    id: str = Field(min_length=1)

    text: str = Field(min_length=1)

    priority: Literal[
        "high",
        "medium",
        "low",
    ]

    finding_ids: list[str] = Field(
        default_factory=list
    )


# ---------------------------------------------------------
# COMPLETE ANALYSIS RESPONSE
# ---------------------------------------------------------

class AnalysisResponse(ContractModel):
    """Complete response returned by the analysis endpoint."""

    analysis_id: str = Field(min_length=1)

    mode: str = Field(min_length=1)

    project_type: str = Field(min_length=1)

    findings: list[Finding] = Field(default_factory=list)

    brief: ProjectBrief

    checklist: list[ChecklistItem] = Field(
        default_factory=list
    )

    questions: list[ClarificationQuestion] = Field(
        default_factory=list
    )

    notice: str | None = None


# ---------------------------------------------------------
# STANDARDIZED ERROR RESPONSE
# ---------------------------------------------------------

class ErrorDetail(ContractModel):
    """Structured API error information."""

    code: str
    message: str


class ErrorResponse(ContractModel):
    """Standard error envelope."""

    error: ErrorDetail
