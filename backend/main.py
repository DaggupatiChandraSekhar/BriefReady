
"""
BriefReady API Application Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi.errors import RateLimitExceeded

from backend.config import settings
from backend.api.routes import router, limiter
from backend.api.errors import (
    register_error_handlers,
    create_error_response,
)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Structured project request analysis API.",
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://briefready-frontend-iwdj.onrender.com",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    lambda request, exc: create_error_response(
        429,
        "RATE_LIMIT_EXCEEDED",
        "Too many requests. Please try again later.",
    ),
)


# Global application error handlers
register_error_handlers(app)


# API routes
app.include_router(
    router,
    prefix=settings.API_V1_PREFIX,
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "message": "BriefReady API is running.",
    }
