"""
Stack0 SDK
Official Python SDK for Stack0 services

Example:
    from stack0 import Stack0

    stack0 = Stack0(api_key="stack0_...")

    # Send an email
    stack0.mail.send(SendEmailRequest(
        from_="noreply@example.com",
        to="user@example.com",
        subject="Hello",
        html="<p>World</p>",
    ))

    # Capture a screenshot
    screenshot = stack0.screenshots.capture_and_wait(CreateScreenshotRequest(
        url="https://example.com",
        format="png",
        full_page=True,
    ))

    # Extract content from a page
    extraction = stack0.extraction.extract_and_wait(CreateExtractionRequest(
        url="https://example.com/article",
        mode="markdown",
    ))
"""

from __future__ import annotations

import warnings
from typing import Any

from ._client.http import AsyncHTTPClient, HTTPClient
from ._exceptions import Stack0Error, Stack0APIError, Stack0AuthenticationError, Stack0RateLimitError
from ._types import Environment, BatchJobStatus, ScheduleFrequency

from .mail.client import AsyncMail, Mail
from .cdn.client import AsyncCDN, CDN
from .screenshots.client import AsyncScreenshots, Screenshots
from .extraction.client import AsyncExtraction, Extraction
from .integrations.client import AsyncIntegrations, Integrations
from .marketing.client import AsyncMarketing, Marketing
from .webdata.client import AsyncWebdata, Webdata


class Stack0:
    """
    Main Stack0 SDK class.
    Provides access to all Stack0 services.

    Example:
        stack0 = Stack0(api_key="stack0_...")

        # Send an email
        stack0.mail.send(SendEmailRequest(
            from_="noreply@example.com",
            to="user@example.com",
            subject="Hello",
            html="<p>World</p>",
        ))

        # Upload a file to CDN
        asset = stack0.cdn.upload(UploadAssetRequest(
            project_slug="my-project",
            file=file_bytes,
            filename="image.jpg",
            mime_type="image/jpeg",
        ))

        # Capture a screenshot
        screenshot = stack0.screenshots.capture_and_wait(CreateScreenshotRequest(
            url="https://example.com",
            format="png",
            full_page=True,
        ))
    """

    mail: Mail
    cdn: CDN
    screenshots: Screenshots
    extraction: Extraction
    integrations: Integrations
    marketing: Marketing
    webdata: Webdata  # Deprecated

    def __init__(
        self,
        api_key: str,
        base_url: str | None = None,
        cdn_url: str | None = None,
        timeout: float = 30.0,
    ) -> None:
        """
        Initialize the Stack0 client.

        Args:
            api_key: Your Stack0 API key
            base_url: Optional custom base URL for the API
            cdn_url: Optional CDN base URL for image transformations
            timeout: Request timeout in seconds (default: 30.0)
        """
        self._http = HTTPClient(api_key=api_key, base_url=base_url, timeout=timeout)
        self._cdn_url = cdn_url

        # Initialize sub-clients
        self.mail = Mail(self._http)
        self.cdn = CDN(self._http, cdn_url=cdn_url)
        self.screenshots = Screenshots(self._http)
        self.extraction = Extraction(self._http)
        self.integrations = Integrations(self._http)
        self.marketing = Marketing(self._http)

        # Initialize deprecated webdata client lazily to avoid warning on import
        self._webdata: Webdata | None = None

    @property
    def webdata(self) -> Webdata:
        """Deprecated: Use screenshots and extraction clients instead."""
        if self._webdata is None:
            warnings.warn(
                "webdata is deprecated. Use screenshots and extraction clients instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            # Create without warning (warning already shown)
            self._webdata = Webdata.__new__(Webdata)
            self._webdata._screenshots = self.screenshots
            self._webdata._extraction = self.extraction
        return self._webdata

    def __enter__(self) -> Stack0:
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    def close(self) -> None:
        """Close the HTTP client and release resources."""
        self._http.close()


class AsyncStack0:
    """
    Async main Stack0 SDK class.
    Provides access to all Stack0 services using async/await.

    Example:
        async with AsyncStack0(api_key="stack0_...") as stack0:
            # Send an email
            await stack0.mail.send(SendEmailRequest(
                from_="noreply@example.com",
                to="user@example.com",
                subject="Hello",
                html="<p>World</p>",
            ))

            # Capture a screenshot
            screenshot = await stack0.screenshots.capture_and_wait(CreateScreenshotRequest(
                url="https://example.com",
                format="png",
                full_page=True,
            ))
    """

    mail: AsyncMail
    cdn: AsyncCDN
    screenshots: AsyncScreenshots
    extraction: AsyncExtraction
    integrations: AsyncIntegrations
    marketing: AsyncMarketing
    webdata: AsyncWebdata  # Deprecated

    def __init__(
        self,
        api_key: str,
        base_url: str | None = None,
        cdn_url: str | None = None,
        timeout: float = 30.0,
    ) -> None:
        """
        Initialize the async Stack0 client.

        Args:
            api_key: Your Stack0 API key
            base_url: Optional custom base URL for the API
            cdn_url: Optional CDN base URL for image transformations
            timeout: Request timeout in seconds (default: 30.0)
        """
        self._http = AsyncHTTPClient(api_key=api_key, base_url=base_url, timeout=timeout)
        self._cdn_url = cdn_url

        # Initialize sub-clients
        self.mail = AsyncMail(self._http)
        self.cdn = AsyncCDN(self._http, cdn_url=cdn_url)
        self.screenshots = AsyncScreenshots(self._http)
        self.extraction = AsyncExtraction(self._http)
        self.integrations = AsyncIntegrations(self._http)
        self.marketing = AsyncMarketing(self._http)

        # Initialize deprecated webdata client lazily to avoid warning on import
        self._webdata: AsyncWebdata | None = None

    @property
    def webdata(self) -> AsyncWebdata:
        """Deprecated: Use screenshots and extraction clients instead."""
        if self._webdata is None:
            warnings.warn(
                "webdata is deprecated. Use screenshots and extraction clients instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            # Create without warning (warning already shown)
            self._webdata = AsyncWebdata.__new__(AsyncWebdata)
            self._webdata._screenshots = self.screenshots
            self._webdata._extraction = self.extraction
        return self._webdata

    async def __aenter__(self) -> AsyncStack0:
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.close()

    async def close(self) -> None:
        """Close the HTTP client and release resources."""
        await self._http.close()


# Export main clients
__all__ = [
    # Main clients
    "Stack0",
    "AsyncStack0",
    # Exceptions
    "Stack0Error",
    "Stack0APIError",
    "Stack0AuthenticationError",
    "Stack0RateLimitError",
    # Shared types
    "Environment",
    "BatchJobStatus",
    "ScheduleFrequency",
]
