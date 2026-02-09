"""
Pytest configuration and fixtures for Stack0 SDK tests
"""

from __future__ import annotations

from typing import Any, Generator
from unittest.mock import MagicMock, patch

import httpx
import pytest

from stack0 import AsyncStack0, Stack0


@pytest.fixture
def api_key() -> str:
    """Test API key"""
    return "stack0_test_key_123"


@pytest.fixture
def base_url() -> str:
    """Test base URL"""
    return "https://api.stack0.dev/v1"


@pytest.fixture
def mock_response() -> dict[str, Any]:
    """Base mock response"""
    return {"success": True}


def create_mock_response(data: dict[str, Any], status_code: int = 200) -> httpx.Response:
    """Create a mock httpx Response"""
    return httpx.Response(
        status_code=status_code,
        json=data,
        request=httpx.Request("GET", "https://api.stack0.dev/test"),
    )


@pytest.fixture
def mock_httpx_client() -> Generator[MagicMock, None, None]:
    """Mock httpx Client"""
    with patch("httpx.Client") as mock:
        client_instance = MagicMock()
        mock.return_value = client_instance
        mock.return_value.__enter__ = MagicMock(return_value=client_instance)
        mock.return_value.__exit__ = MagicMock(return_value=False)
        yield client_instance


@pytest.fixture
def mock_async_httpx_client() -> Generator[MagicMock, None, None]:
    """Mock httpx AsyncClient"""
    with patch("httpx.AsyncClient") as mock:
        client_instance = MagicMock()
        mock.return_value = client_instance
        mock.return_value.__aenter__ = MagicMock(return_value=client_instance)
        mock.return_value.__aexit__ = MagicMock(return_value=False)
        yield client_instance


@pytest.fixture
def stack0_client(api_key: str, mock_httpx_client: MagicMock) -> Stack0:
    """Create a Stack0 client with mocked HTTP"""
    with patch("stack0._client.http.httpx") as mock_httpx:
        mock_httpx.Client.return_value = mock_httpx_client
        client = Stack0(api_key=api_key)
        return client


@pytest.fixture
def async_stack0_client(api_key: str, mock_async_httpx_client: MagicMock) -> AsyncStack0:
    """Create an AsyncStack0 client with mocked HTTP"""
    with patch("stack0._client.http.httpx") as mock_httpx:
        mock_httpx.AsyncClient.return_value = mock_async_httpx_client
        client = AsyncStack0(api_key=api_key)
        return client


class MockHTTPClient:
    """Mock HTTP client for testing"""

    def __init__(self, responses: dict[str, dict[str, Any]] | None = None) -> None:
        self.responses = responses or {}
        self.requests: list[dict[str, Any]] = []
        self.api_key = "test_key"
        self.base_url = "https://api.stack0.dev/v1"

    def _get_response(self, method: str, path: str) -> dict[str, Any]:
        """Get a mock response for the given request"""
        key = f"{method}:{path}"
        if key in self.responses:
            return self.responses[key]
        # Check for partial path match
        for resp_key, resp_value in self.responses.items():
            resp_method, resp_path = resp_key.split(":", 1)
            if resp_method == method and path.startswith(resp_path.split("?")[0]):
                return resp_value
        # Default response
        return {"success": True}

    def get(self, path: str) -> dict[str, Any]:
        self.requests.append({"method": "GET", "path": path})
        return self._get_response("GET", path)

    def post(self, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        self.requests.append({"method": "POST", "path": path, "body": body or {}})
        return self._get_response("POST", path)

    def put(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "PUT", "path": path, "body": body})
        return self._get_response("PUT", path)

    def patch(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "PATCH", "path": path, "body": body})
        return self._get_response("PATCH", path)

    def delete(self, path: str) -> dict[str, Any]:
        self.requests.append({"method": "DELETE", "path": path})
        return self._get_response("DELETE", path)

    def delete_with_body(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "DELETE", "path": path, "body": body})
        return self._get_response("DELETE", path)

    def upload(self, path: str, file: bytes, data: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "POST", "path": path, "data": data, "file_size": len(file)})
        return self._get_response("POST", path)

    def close(self) -> None:
        pass


class MockAsyncHTTPClient:
    """Mock async HTTP client for testing"""

    def __init__(self, responses: dict[str, dict[str, Any]] | None = None) -> None:
        self.responses = responses or {}
        self.requests: list[dict[str, Any]] = []
        self.api_key = "test_key"
        self.base_url = "https://api.stack0.dev/v1"

    def _get_response(self, method: str, path: str) -> dict[str, Any]:
        """Get a mock response for the given request"""
        key = f"{method}:{path}"
        if key in self.responses:
            return self.responses[key]
        # Check for partial path match
        for resp_key, resp_value in self.responses.items():
            resp_method, resp_path = resp_key.split(":", 1)
            if resp_method == method and path.startswith(resp_path.split("?")[0]):
                return resp_value
        # Default response
        return {"success": True}

    async def get(self, path: str) -> dict[str, Any]:
        self.requests.append({"method": "GET", "path": path})
        return self._get_response("GET", path)

    async def post(self, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        self.requests.append({"method": "POST", "path": path, "body": body or {}})
        return self._get_response("POST", path)

    async def put(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "PUT", "path": path, "body": body})
        return self._get_response("PUT", path)

    async def patch(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "PATCH", "path": path, "body": body})
        return self._get_response("PATCH", path)

    async def delete(self, path: str) -> dict[str, Any]:
        self.requests.append({"method": "DELETE", "path": path})
        return self._get_response("DELETE", path)

    async def delete_with_body(self, path: str, body: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "DELETE", "path": path, "body": body})
        return self._get_response("DELETE", path)

    async def upload(self, path: str, file: bytes, data: dict[str, Any]) -> dict[str, Any]:
        self.requests.append({"method": "POST", "path": path, "data": data, "file_size": len(file)})
        return self._get_response("POST", path)

    async def close(self) -> None:
        pass


@pytest.fixture
def mock_http() -> MockHTTPClient:
    """Create a mock HTTP client"""
    return MockHTTPClient()


@pytest.fixture
def mock_async_http() -> MockAsyncHTTPClient:
    """Create a mock async HTTP client"""
    return MockAsyncHTTPClient()
