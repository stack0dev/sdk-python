"""
Type definitions for Stack0 Screenshot API
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from .._types import BatchJobStatus, Environment, ScheduleFrequency


ScreenshotStatus = Literal["pending", "processing", "completed", "failed"]
ScreenshotFormat = Literal["png", "jpeg", "webp", "pdf"]
DeviceType = Literal["desktop", "tablet", "mobile"]
ResourceType = Literal["image", "stylesheet", "script", "font", "media", "xhr", "fetch", "websocket"]


class Clip(BaseModel):
    """Clip region for screenshot"""
    model_config = ConfigDict(populate_by_name=True)

    x: int
    y: int
    width: int
    height: int


class Cookie(BaseModel):
    """Cookie for screenshot request"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    value: str
    domain: str | None = None


class Screenshot(BaseModel):
    """Screenshot result"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: Environment
    url: str
    format: ScreenshotFormat
    quality: int | None = None
    full_page: bool = Field(alias="fullPage")
    device_type: DeviceType = Field(alias="deviceType")
    viewport_width: int | None = Field(default=None, alias="viewportWidth")
    viewport_height: int | None = Field(default=None, alias="viewportHeight")
    status: ScreenshotStatus
    image_url: str | None = Field(default=None, alias="imageUrl")
    image_size: int | None = Field(default=None, alias="imageSize")
    image_width: int | None = Field(default=None, alias="imageWidth")
    image_height: int | None = Field(default=None, alias="imageHeight")
    error: str | None = None
    processing_time_ms: int | None = Field(default=None, alias="processingTimeMs")
    metadata: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class CreateScreenshotRequest(BaseModel):
    """Request to create a screenshot"""
    model_config = ConfigDict(populate_by_name=True)

    url: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    format: ScreenshotFormat | None = None
    quality: int | None = None
    full_page: bool | None = Field(default=None, alias="fullPage")
    device_type: DeviceType | None = Field(default=None, alias="deviceType")
    viewport_width: int | None = Field(default=None, alias="viewportWidth")
    viewport_height: int | None = Field(default=None, alias="viewportHeight")
    device_scale_factor: float | None = Field(default=None, alias="deviceScaleFactor")
    wait_for_selector: str | None = Field(default=None, alias="waitForSelector")
    wait_for_timeout: int | None = Field(default=None, alias="waitForTimeout")
    block_ads: bool | None = Field(default=None, alias="blockAds")
    block_cookie_banners: bool | None = Field(default=None, alias="blockCookieBanners")
    block_chat_widgets: bool | None = Field(default=None, alias="blockChatWidgets")
    block_trackers: bool | None = Field(default=None, alias="blockTrackers")
    block_urls: list[str] | None = Field(default=None, alias="blockUrls")
    block_resources: list[ResourceType] | None = Field(default=None, alias="blockResources")
    dark_mode: bool | None = Field(default=None, alias="darkMode")
    custom_css: str | None = Field(default=None, alias="customCss")
    custom_js: str | None = Field(default=None, alias="customJs")
    headers: dict[str, str] | None = None
    cookies: list[Cookie] | None = None
    selector: str | None = None
    hide_selectors: list[str] | None = Field(default=None, alias="hideSelectors")
    click_selector: str | None = Field(default=None, alias="clickSelector")
    omit_background: bool | None = Field(default=None, alias="omitBackground")
    user_agent: str | None = Field(default=None, alias="userAgent")
    clip: Clip | None = None
    thumbnail_width: int | None = Field(default=None, alias="thumbnailWidth")
    thumbnail_height: int | None = Field(default=None, alias="thumbnailHeight")
    cache_key: str | None = Field(default=None, alias="cacheKey")
    cache_ttl: int | None = Field(default=None, alias="cacheTtl")
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    webhook_secret: str | None = Field(default=None, alias="webhookSecret")
    metadata: dict[str, Any] | None = None


class CreateScreenshotResponse(BaseModel):
    """Response from creating a screenshot"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    status: ScreenshotStatus


class GetScreenshotRequest(BaseModel):
    """Request to get a screenshot"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")


class ListScreenshotsRequest(BaseModel):
    """Request to list screenshots"""
    model_config = ConfigDict(populate_by_name=True)

    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    status: ScreenshotStatus | None = None
    url: str | None = None
    limit: int | None = None
    cursor: str | None = None


class ListScreenshotsResponse(BaseModel):
    """Response from listing screenshots"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[Screenshot]
    next_cursor: str | None = Field(default=None, alias="nextCursor")


# Batch types
class BatchScreenshotConfig(BaseModel):
    """Configuration for batch screenshots"""
    model_config = ConfigDict(populate_by_name=True)

    format: ScreenshotFormat | None = None
    quality: int | None = None
    full_page: bool | None = Field(default=None, alias="fullPage")
    device_type: DeviceType | None = Field(default=None, alias="deviceType")
    viewport_width: int | None = Field(default=None, alias="viewportWidth")
    viewport_height: int | None = Field(default=None, alias="viewportHeight")
    block_ads: bool | None = Field(default=None, alias="blockAds")
    block_cookie_banners: bool | None = Field(default=None, alias="blockCookieBanners")
    wait_for_selector: str | None = Field(default=None, alias="waitForSelector")
    wait_for_timeout: int | None = Field(default=None, alias="waitForTimeout")


class BatchScreenshotJob(BaseModel):
    """Batch screenshot job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: Environment
    type: Literal["screenshot"]
    name: str | None = None
    status: BatchJobStatus
    urls: list[str]
    config: dict[str, Any]
    total_urls: int = Field(alias="totalUrls")
    processed_urls: int = Field(alias="processedUrls")
    successful_urls: int = Field(alias="successfulUrls")
    failed_urls: int = Field(alias="failedUrls")
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    metadata: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    started_at: datetime | None = Field(default=None, alias="startedAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class CreateBatchScreenshotsRequest(BaseModel):
    """Request to create batch screenshots"""
    model_config = ConfigDict(populate_by_name=True)

    urls: list[str]
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    name: str | None = None
    config: BatchScreenshotConfig | None = None
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    webhook_secret: str | None = Field(default=None, alias="webhookSecret")
    metadata: dict[str, Any] | None = None


class CreateBatchResponse(BaseModel):
    """Response from creating batch job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    status: BatchJobStatus
    total_urls: int = Field(alias="totalUrls")


class GetBatchJobRequest(BaseModel):
    """Request to get a batch job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")


class ListBatchJobsRequest(BaseModel):
    """Request to list batch jobs"""
    model_config = ConfigDict(populate_by_name=True)

    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    status: BatchJobStatus | None = None
    limit: int | None = None
    cursor: str | None = None


class ScreenshotBatchJobsResponse(BaseModel):
    """Response from listing batch jobs"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[BatchScreenshotJob]
    next_cursor: str | None = Field(default=None, alias="nextCursor")


# Schedule types
class ScreenshotScheduleConfig(BaseModel):
    """Configuration for scheduled screenshots"""
    model_config = ConfigDict(populate_by_name=True)

    format: ScreenshotFormat | None = None
    quality: int | None = None
    full_page: bool | None = Field(default=None, alias="fullPage")
    device_type: DeviceType | None = Field(default=None, alias="deviceType")
    viewport_width: int | None = Field(default=None, alias="viewportWidth")
    viewport_height: int | None = Field(default=None, alias="viewportHeight")
    block_ads: bool | None = Field(default=None, alias="blockAds")
    block_cookie_banners: bool | None = Field(default=None, alias="blockCookieBanners")
    wait_for_selector: str | None = Field(default=None, alias="waitForSelector")
    wait_for_timeout: int | None = Field(default=None, alias="waitForTimeout")


class ScreenshotSchedule(BaseModel):
    """Screenshot schedule"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: Environment
    name: str
    url: str
    type: Literal["screenshot"]
    frequency: ScheduleFrequency
    config: dict[str, Any]
    is_active: bool = Field(alias="isActive")
    detect_changes: bool = Field(alias="detectChanges")
    change_threshold: float | None = Field(default=None, alias="changeThreshold")
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    total_runs: int = Field(alias="totalRuns")
    successful_runs: int = Field(alias="successfulRuns")
    failed_runs: int = Field(alias="failedRuns")
    last_run_at: datetime | None = Field(default=None, alias="lastRunAt")
    next_run_at: datetime | None = Field(default=None, alias="nextRunAt")
    metadata: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")


class CreateScreenshotScheduleRequest(BaseModel):
    """Request to create screenshot schedule"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    url: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    frequency: ScheduleFrequency | None = None
    config: ScreenshotScheduleConfig
    detect_changes: bool | None = Field(default=None, alias="detectChanges")
    change_threshold: float | None = Field(default=None, alias="changeThreshold")
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    webhook_secret: str | None = Field(default=None, alias="webhookSecret")
    metadata: dict[str, Any] | None = None


class CreateScheduleResponse(BaseModel):
    """Response from creating schedule"""
    model_config = ConfigDict(populate_by_name=True)

    id: str


class GetScheduleRequest(BaseModel):
    """Request to get a schedule"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")


class ListSchedulesRequest(BaseModel):
    """Request to list schedules"""
    model_config = ConfigDict(populate_by_name=True)

    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    is_active: bool | None = Field(default=None, alias="isActive")
    limit: int | None = None
    cursor: str | None = None


class UpdateScreenshotScheduleRequest(BaseModel):
    """Request to update screenshot schedule"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    name: str | None = None
    frequency: ScheduleFrequency | None = None
    config: dict[str, Any] | None = None
    is_active: bool | None = Field(default=None, alias="isActive")
    detect_changes: bool | None = Field(default=None, alias="detectChanges")
    change_threshold: float | None = Field(default=None, alias="changeThreshold")
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    webhook_secret: str | None = Field(default=None, alias="webhookSecret")
    metadata: dict[str, Any] | None = None


class ScreenshotSchedulesResponse(BaseModel):
    """Response from listing schedules"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[ScreenshotSchedule]
    next_cursor: str | None = Field(default=None, alias="nextCursor")
