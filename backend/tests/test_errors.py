"""
BriefReady Error Handling Tests
"""

from backend.api.errors import create_error_response


def test_error_response_structure():
    """Error responses should follow the API contract."""

    response = create_error_response(
        status_code=400,
        code="EMPTY_REQUEST",
        message="Please enter a project request before analyzing.",
    )

    assert response.status_code == 400

    assert response.body == (
        b'{"error":{"code":"EMPTY_REQUEST",'
        b'"message":"Please enter a project request before analyzing."}}'
    )


def test_request_too_long_error():
    """Oversized request error should use the correct code."""

    response = create_error_response(
        status_code=413,
        code="REQUEST_TOO_LONG",
        message="Project request cannot exceed 10,000 characters.",
    )

    assert response.status_code == 413

    assert b"REQUEST_TOO_LONG" in response.body


def test_analysis_failed_error():
    """Unexpected analysis failures should use a safe response."""

    response = create_error_response(
        status_code=500,
        code="ANALYSIS_FAILED",
        message="Project analysis could not be completed.",
    )

    assert response.status_code == 500

    assert b"ANALYSIS_FAILED" in response.body