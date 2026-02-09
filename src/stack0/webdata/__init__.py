"""
Stack0 Webdata SDK (DEPRECATED)
Use `screenshots` and `extraction` modules instead.
"""

import warnings

from .client import AsyncWebdata, Webdata

# Re-export types from screenshots and extraction modules for backward compatibility
from ..screenshots.types import (
    Clip,
    Cookie,
    CreateScreenshotRequest,
    CreateScreenshotResponse,
    DeviceType,
    GetScreenshotRequest,
    ListScreenshotsRequest,
    ListScreenshotsResponse,
    ResourceType,
    Screenshot,
    ScreenshotFormat,
    ScreenshotStatus,
)
from ..extraction.types import (
    CreateExtractionRequest,
    CreateExtractionResponse,
    ExtractionMode,
    ExtractionResult,
    ExtractionStatus,
    GetExtractionRequest,
    ListExtractionsRequest,
    ListExtractionsResponse,
    PageMetadata,
)

warnings.warn(
    "The webdata module is deprecated. Use `screenshots` and `extraction` modules instead.",
    DeprecationWarning,
    stacklevel=2,
)

__all__ = [
    # Clients
    "Webdata",
    "AsyncWebdata",
    # Screenshot types
    "Screenshot",
    "ScreenshotStatus",
    "ScreenshotFormat",
    "DeviceType",
    "ResourceType",
    "Clip",
    "Cookie",
    "CreateScreenshotRequest",
    "CreateScreenshotResponse",
    "GetScreenshotRequest",
    "ListScreenshotsRequest",
    "ListScreenshotsResponse",
    # Extraction types
    "ExtractionResult",
    "ExtractionStatus",
    "ExtractionMode",
    "PageMetadata",
    "CreateExtractionRequest",
    "CreateExtractionResponse",
    "GetExtractionRequest",
    "ListExtractionsRequest",
    "ListExtractionsResponse",
]
