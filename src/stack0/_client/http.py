"""
HTTP client for Stack0 API
Handles authentication, request/response formatting, and error handling
"""

from __future__ import annotations

from typing import Any

import httpx

from .._exceptions import (
    APIError,
    AuthenticationError,
    NetworkError,
    NotFoundError,
    PermissionError,
    RateLimitError,
    ValidationError,
)

DEFAULT_BASE_URL = "https://api.stack0.dev/v1"
DEFAULT_TIMEOUT = 30.0


class HTTPClient:
    """Synchronous HTTP client for Stack0 API"""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._client = httpx.Client(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    def _handle_response(self, response: httpx.Response) -> Any:
        """Handle API response and raise appropriate exceptions"""
        if response.is_success:
            if response.status_code == 204:
                return None
            try:
                return response.json()
            except Exception:
                return None

        # Handle error responses
        try:
            error_body = response.json()
        except Exception:
            error_body = {"message": response.text or response.reason_phrase}

        message = error_body.get("message", f"HTTP {response.status_code}")
        code = error_body.get("code")
        status_code = response.status_code

        if status_code == 401:
            raise AuthenticationError(message, status_code, code, error_body)
        elif status_code == 403:
            raise PermissionError(message, status_code, code, error_body)
        elif status_code == 404:
            raise NotFoundError(message, status_code, code, error_body)
        elif status_code == 429:
            retry_after = response.headers.get("Retry-After")
            raise RateLimitError(
                message,
                status_code,
                code,
                error_body,
                int(retry_after) if retry_after else None,
            )
        elif status_code == 400:
            raise ValidationError(message, status_code, code, error_body)
        else:
            raise APIError(message, status_code, code, error_body)

    def _make_request(
        self,
        method: str,
        path: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Make an HTTP request"""
        try:
            if body is not None:
                response = self._client.request(method, path, json=body)
            else:
                response = self._client.request(method, path)
            return self._handle_response(response)
        except httpx.TimeoutException as e:
            raise NetworkError(f"Request timed out: {e}") from e
        except httpx.RequestError as e:
            raise NetworkError(f"Network error: {e}") from e

    def get(self, path: str) -> Any:
        """Make a GET request"""
        return self._make_request("GET", path)

    def post(self, path: str, body: dict[str, Any] | None = None) -> Any:
        """Make a POST request"""
        return self._make_request("POST", path, body or {})

    def put(self, path: str, body: dict[str, Any]) -> Any:
        """Make a PUT request"""
        return self._make_request("PUT", path, body)

    def patch(self, path: str, body: dict[str, Any]) -> Any:
        """Make a PATCH request"""
        return self._make_request("PATCH", path, body)

    def delete(self, path: str) -> Any:
        """Make a DELETE request"""
        return self._make_request("DELETE", path)

    def delete_with_body(self, path: str, body: dict[str, Any]) -> Any:
        """Make a DELETE request with a body"""
        return self._make_request("DELETE", path, body)

    def close(self) -> None:
        """Close the HTTP client"""
        self._client.close()

    def __enter__(self) -> "HTTPClient":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()


class AsyncHTTPClient:
    """Asynchronous HTTP client for Stack0 API"""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    async def _handle_response(self, response: httpx.Response) -> Any:
        """Handle API response and raise appropriate exceptions"""
        if response.is_success:
            if response.status_code == 204:
                return None
            try:
                return response.json()
            except Exception:
                return None

        # Handle error responses
        try:
            error_body = response.json()
        except Exception:
            error_body = {"message": response.text or response.reason_phrase}

        message = error_body.get("message", f"HTTP {response.status_code}")
        code = error_body.get("code")
        status_code = response.status_code

        if status_code == 401:
            raise AuthenticationError(message, status_code, code, error_body)
        elif status_code == 403:
            raise PermissionError(message, status_code, code, error_body)
        elif status_code == 404:
            raise NotFoundError(message, status_code, code, error_body)
        elif status_code == 429:
            retry_after = response.headers.get("Retry-After")
            raise RateLimitError(
                message,
                status_code,
                code,
                error_body,
                int(retry_after) if retry_after else None,
            )
        elif status_code == 400:
            raise ValidationError(message, status_code, code, error_body)
        else:
            raise APIError(message, status_code, code, error_body)

    async def _make_request(
        self,
        method: str,
        path: str,
        body: dict[str, Any] | None = None,
    ) -> Any:
        """Make an HTTP request"""
        try:
            if body is not None:
                response = await self._client.request(method, path, json=body)
            else:
                response = await self._client.request(method, path)
            return await self._handle_response(response)
        except httpx.TimeoutException as e:
            raise NetworkError(f"Request timed out: {e}") from e
        except httpx.RequestError as e:
            raise NetworkError(f"Network error: {e}") from e

    async def get(self, path: str) -> Any:
        """Make a GET request"""
        return await self._make_request("GET", path)

    async def post(self, path: str, body: dict[str, Any] | None = None) -> Any:
        """Make a POST request"""
        return await self._make_request("POST", path, body or {})

    async def put(self, path: str, body: dict[str, Any]) -> Any:
        """Make a PUT request"""
        return await self._make_request("PUT", path, body)

    async def patch(self, path: str, body: dict[str, Any]) -> Any:
        """Make a PATCH request"""
        return await self._make_request("PATCH", path, body)

    async def delete(self, path: str) -> Any:
        """Make a DELETE request"""
        return await self._make_request("DELETE", path)

    async def delete_with_body(self, path: str, body: dict[str, Any]) -> Any:
        """Make a DELETE request with a body"""
        return await self._make_request("DELETE", path, body)

    async def close(self) -> None:
        """Close the HTTP client"""
        await self._client.aclose()

    async def __aenter__(self) -> "AsyncHTTPClient":
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.close()
