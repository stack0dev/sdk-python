"""
Stack0 SDK Exceptions
"""

from __future__ import annotations

from typing import Any


class Stack0Error(Exception):
    """Base exception for Stack0 SDK"""

    pass


class APIError(Stack0Error):
    """Exception raised when the API returns an error response"""

    def __init__(
        self,
        message: str,
        status_code: int,
        code: str | None = None,
        response: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.response = response

    def __str__(self) -> str:
        if self.code:
            return f"[{self.code}] {self.message} (HTTP {self.status_code})"
        return f"{self.message} (HTTP {self.status_code})"


class AuthenticationError(APIError):
    """Exception raised when authentication fails (401)"""

    pass


class PermissionError(APIError):
    """Exception raised when permission is denied (403)"""

    pass


class NotFoundError(APIError):
    """Exception raised when a resource is not found (404)"""

    pass


class RateLimitError(APIError):
    """Exception raised when rate limit is exceeded (429)"""

    def __init__(
        self,
        message: str,
        status_code: int = 429,
        code: str | None = None,
        response: dict[str, Any] | None = None,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(message, status_code, code, response)
        self.retry_after = retry_after


class ValidationError(APIError):
    """Exception raised when request validation fails (400)"""

    pass


class TimeoutError(Stack0Error):
    """Exception raised when an operation times out"""

    pass


class NetworkError(Stack0Error):
    """Exception raised when a network error occurs"""

    pass
