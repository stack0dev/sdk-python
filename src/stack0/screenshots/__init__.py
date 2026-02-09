"""
Stack0 Screenshots SDK
Capture high-quality screenshots of any webpage
"""

from .client import AsyncScreenshots, Screenshots
from .types import (
    BatchScreenshotConfig,
    BatchScreenshotJob,
    Clip,
    Cookie,
    CreateBatchResponse,
    CreateBatchScreenshotsRequest,
    CreateScheduleResponse,
    CreateScreenshotRequest,
    CreateScreenshotResponse,
    CreateScreenshotScheduleRequest,
    DeviceType,
    GetBatchJobRequest,
    GetScheduleRequest,
    GetScreenshotRequest,
    ListBatchJobsRequest,
    ListSchedulesRequest,
    ListScreenshotsRequest,
    ListScreenshotsResponse,
    ResourceType,
    Screenshot,
    ScreenshotBatchJobsResponse,
    ScreenshotFormat,
    ScreenshotSchedule,
    ScreenshotScheduleConfig,
    ScreenshotSchedulesResponse,
    ScreenshotStatus,
    UpdateScreenshotScheduleRequest,
)

__all__ = [
    # Clients
    "Screenshots",
    "AsyncScreenshots",
    # Types
    "BatchScreenshotConfig",
    "BatchScreenshotJob",
    "Clip",
    "Cookie",
    "CreateBatchResponse",
    "CreateBatchScreenshotsRequest",
    "CreateScheduleResponse",
    "CreateScreenshotRequest",
    "CreateScreenshotResponse",
    "CreateScreenshotScheduleRequest",
    "DeviceType",
    "GetBatchJobRequest",
    "GetScheduleRequest",
    "GetScreenshotRequest",
    "ListBatchJobsRequest",
    "ListSchedulesRequest",
    "ListScreenshotsRequest",
    "ListScreenshotsResponse",
    "ResourceType",
    "Screenshot",
    "ScreenshotBatchJobsResponse",
    "ScreenshotFormat",
    "ScreenshotSchedule",
    "ScreenshotScheduleConfig",
    "ScreenshotSchedulesResponse",
    "ScreenshotStatus",
    "UpdateScreenshotScheduleRequest",
]
