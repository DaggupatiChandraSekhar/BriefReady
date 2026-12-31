
"""
BriefReady Analysis Service

Connects the FastAPI backend to the NLP engine.
"""

from typing import Any
from uuid import uuid4

from starlette.concurrency import run_in_threadpool

from engine.rules import analyze_request as engine_analyze_request
from backend.schemas.models import AnalysisResponse


async def analyze_request(
    text: str,
    assisted: bool = False,
) -> AnalysisResponse:

    if not isinstance(text, str):
        raise TypeError("Analysis text must be a string.")

    if not text.strip():
        raise ValueError("Analysis text cannot be empty.")

    if len(text) > 10_000:
        raise ValueError("Analysis text exceeds the maximum length.")

    # Run synchronous NLP processing outside the async event loop.
    result: dict[str, Any] = await run_in_threadpool(
        engine_analyze_request,
        text,
        assisted,
    )

    if not isinstance(result, dict):
        raise TypeError("NLP engine must return a dictionary.")

    # Backend owns analysis ID generation according to API contract.
    result = dict(result)
    result["analysisId"] = f"analysis-{uuid4().hex[:12]}"

    # Validate the complete engine response against our API schema.
    return AnalysisResponse.model_validate(result)
