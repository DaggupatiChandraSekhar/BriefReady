
"""
BriefReady API Routes
"""

from fastapi import APIRouter, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from backend.config import settings
from backend.schemas.models import (
    AnalysisRequest,
    AnalysisResponse,
)
from backend.services.analysis_service import analyze_request


router = APIRouter()

# Rate limit: 30 requests per minute per client IP.
# This is an initial MVP configuration.
limiter = Limiter(key_func=get_remote_address)


@router.get("/health", tags=["Health"])
async def health_check():
    """Check API availability."""

    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


@router.post(
    "/analyses",
    response_model=AnalysisResponse,
    response_model_by_alias=True,
    tags=["Analysis"],
)
@limiter.limit("30/minute")
async def create_analysis(
    request: Request,
    payload: AnalysisRequest,
):
    """Analyze an original client project request."""

    # Reject empty or whitespace-only requests.
    if not payload.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a project request before analyzing.",
        )

    # Never silently truncate the original request.
    if len(payload.text) > settings.MAX_REQUEST_CHARS:
        raise HTTPException(
            status_code=413,
            detail="Project request cannot exceed 10,000 characters.",
        )

    try:
        result = await analyze_request(
            text=payload.text,
            assisted=payload.assisted,
        )

        # Validate engine/service output against the API contract.
        if isinstance(result, AnalysisResponse):
            validated_result = result
        else:
            validated_result = AnalysisResponse.model_validate(result)

        return validated_result

    except Exception as exc:
        # Log internal errors server-side, never expose them to clients.
        import logging

        logging.getLogger(__name__).exception(
            "Project analysis failed."
        )

        raise HTTPException(
            status_code=500,
            detail="Project analysis could not be completed.",
        ) from exc
