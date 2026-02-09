"""
Stack0 Webdata Client (DEPRECATED)
Use `Screenshots` and `Extraction` clients instead.
"""

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING

from ..screenshots.client import AsyncScreenshots, Screenshots
from ..extraction.client import AsyncExtraction, Extraction
from ..screenshots.types import (
    CreateScreenshotRequest,
    CreateScreenshotResponse,
    GetScreenshotRequest,
    ListScreenshotsRequest,
    ListScreenshotsResponse,
    Screenshot,
)
from ..extraction.types import (
    CreateExtractionRequest,
    CreateExtractionResponse,
    ExtractionResult,
    GetExtractionRequest,
    ListExtractionsRequest,
    ListExtractionsResponse,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Webdata:
    """
    Webdata client for screenshots and extractions.

    DEPRECATED: Use `Screenshots` and `Extraction` clients instead.
    This class is kept for backward compatibility.
    """

    def __init__(self, http: HTTPClient) -> None:
        warnings.warn(
            "Webdata is deprecated. Use Screenshots and Extraction clients instead.",
            DeprecationWarning,
            stacklevel=2,
        )
        self._screenshots = Screenshots(http)
        self._extraction = Extraction(http)

    # Screenshot methods (delegating to Screenshots client)
    def screenshot(self, request: CreateScreenshotRequest) -> CreateScreenshotResponse:
        """Capture a screenshot of a URL"""
        return self._screenshots.capture(request)

    def get_screenshot(self, request: GetScreenshotRequest) -> Screenshot:
        """Get a screenshot by ID"""
        return self._screenshots.get(request)

    def list_screenshots(self, request: ListScreenshotsRequest | None = None) -> ListScreenshotsResponse:
        """List screenshots with pagination and filters"""
        return self._screenshots.list(request)

    def delete_screenshot(self, request: GetScreenshotRequest) -> dict[str, bool]:
        """Delete a screenshot"""
        return self._screenshots.delete(request)

    def screenshot_and_wait(
        self,
        request: CreateScreenshotRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> Screenshot:
        """Capture a screenshot and wait for completion"""
        return self._screenshots.capture_and_wait(request, poll_interval=poll_interval, timeout=timeout)

    # Extraction methods (delegating to Extraction client)
    def extract(self, request: CreateExtractionRequest) -> CreateExtractionResponse:
        """Extract content from a URL"""
        return self._extraction.extract(request)

    def get_extraction(self, request: GetExtractionRequest) -> ExtractionResult:
        """Get an extraction by ID"""
        return self._extraction.get(request)

    def list_extractions(self, request: ListExtractionsRequest | None = None) -> ListExtractionsResponse:
        """List extractions with pagination and filters"""
        return self._extraction.list(request)

    def delete_extraction(self, request: GetExtractionRequest) -> dict[str, bool]:
        """Delete an extraction"""
        return self._extraction.delete(request)

    def extract_and_wait(
        self,
        request: CreateExtractionRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> ExtractionResult:
        """Extract content and wait for completion"""
        return self._extraction.extract_and_wait(request, poll_interval=poll_interval, timeout=timeout)


class AsyncWebdata:
    """
    Async webdata client for screenshots and extractions.

    DEPRECATED: Use `AsyncScreenshots` and `AsyncExtraction` clients instead.
    This class is kept for backward compatibility.
    """

    def __init__(self, http: AsyncHTTPClient) -> None:
        warnings.warn(
            "AsyncWebdata is deprecated. Use AsyncScreenshots and AsyncExtraction clients instead.",
            DeprecationWarning,
            stacklevel=2,
        )
        self._screenshots = AsyncScreenshots(http)
        self._extraction = AsyncExtraction(http)

    # Screenshot methods (delegating to AsyncScreenshots client)
    async def screenshot(self, request: CreateScreenshotRequest) -> CreateScreenshotResponse:
        """Capture a screenshot of a URL"""
        return await self._screenshots.capture(request)

    async def get_screenshot(self, request: GetScreenshotRequest) -> Screenshot:
        """Get a screenshot by ID"""
        return await self._screenshots.get(request)

    async def list_screenshots(self, request: ListScreenshotsRequest | None = None) -> ListScreenshotsResponse:
        """List screenshots with pagination and filters"""
        return await self._screenshots.list(request)

    async def delete_screenshot(self, request: GetScreenshotRequest) -> dict[str, bool]:
        """Delete a screenshot"""
        return await self._screenshots.delete(request)

    async def screenshot_and_wait(
        self,
        request: CreateScreenshotRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> Screenshot:
        """Capture a screenshot and wait for completion"""
        return await self._screenshots.capture_and_wait(request, poll_interval=poll_interval, timeout=timeout)

    # Extraction methods (delegating to AsyncExtraction client)
    async def extract(self, request: CreateExtractionRequest) -> CreateExtractionResponse:
        """Extract content from a URL"""
        return await self._extraction.extract(request)

    async def get_extraction(self, request: GetExtractionRequest) -> ExtractionResult:
        """Get an extraction by ID"""
        return await self._extraction.get(request)

    async def list_extractions(self, request: ListExtractionsRequest | None = None) -> ListExtractionsResponse:
        """List extractions with pagination and filters"""
        return await self._extraction.list(request)

    async def delete_extraction(self, request: GetExtractionRequest) -> dict[str, bool]:
        """Delete an extraction"""
        return await self._extraction.delete(request)

    async def extract_and_wait(
        self,
        request: CreateExtractionRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> ExtractionResult:
        """Extract content and wait for completion"""
        return await self._extraction.extract_and_wait(request, poll_interval=poll_interval, timeout=timeout)
