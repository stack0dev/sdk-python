"""
Type definitions for Stack0 AI Extraction API
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from .._types import BatchJobStatus, Environment, ScheduleFrequency


ExtractionStatus = Literal["pending", "processing", "completed", "failed"]
ExtractionMode = Literal["auto", "schema", "markdown", "raw"]


class Cookie(BaseModel):
    """Cookie for extraction request"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    value: str
    domain: str | None = None


class PageMetadata(BaseModel):
    """Page metadata from extraction"""
    model_config = ConfigDict(populate_by_name=True)

    title: str | None = None
    description: str | None = None
    og_image: str | None = Field(default=None, alias="ogImage")
    favicon: str | None = None
    links: list[str] | None = None
    images: list[str] | None = None


class ExtractionResult(BaseModel):
    """Extraction result"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: Environment
    url: str
    mode: str
    status: ExtractionStatus
    extracted_data: dict[str, Any] | None = Field(default=None, alias="extractedData")
    markdown: str | None = None
    raw_html: str | None = Field(default=None, alias="rawHtml")
    page_metadata: PageMetadata | None = Field(default=None, alias="pageMetadata")
    error: str | None = None
    processing_time_ms: int | None = Field(default=None, alias="processingTimeMs")
    tokens_used: int | None = Field(default=None, alias="tokensUsed")
    metadata: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class CreateExtractionRequest(BaseModel):
    """Request to create an extraction"""
    model_config = ConfigDict(populate_by_name=True)

    url: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    mode: ExtractionMode | None = None
    schema_: dict[str, Any] | None = Field(default=None, alias="schema")
    prompt: str | None = None
    include_links: bool | None = Field(default=None, alias="includeLinks")
    include_images: bool | None = Field(default=None, alias="includeImages")
    include_metadata: bool | None = Field(default=None, alias="includeMetadata")
    wait_for_selector: str | None = Field(default=None, alias="waitForSelector")
    wait_for_timeout: int | None = Field(default=None, alias="waitForTimeout")
    headers: dict[str, str] | None = None
    cookies: list[Cookie] | None = None
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    webhook_secret: str | None = Field(default=None, alias="webhookSecret")
    metadata: dict[str, Any] | None = None


class CreateExtractionResponse(BaseModel):
    """Response from creating an extraction"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    status: ExtractionStatus


class GetExtractionRequest(BaseModel):
    """Request to get an extraction"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")


class ListExtractionsRequest(BaseModel):
    """Request to list extractions"""
    model_config = ConfigDict(populate_by_name=True)

    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    status: ExtractionStatus | None = None
    url: str | None = None
    limit: int | None = None
    cursor: str | None = None


class ListExtractionsResponse(BaseModel):
    """Response from listing extractions"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[ExtractionResult]
    next_cursor: str | None = Field(default=None, alias="nextCursor")


# Batch types
class BatchExtractionConfig(BaseModel):
    """Configuration for batch extractions"""
    model_config = ConfigDict(populate_by_name=True)

    mode: ExtractionMode | None = None
    schema_: dict[str, Any] | None = Field(default=None, alias="schema")
    prompt: str | None = None
    include_links: bool | None = Field(default=None, alias="includeLinks")
    include_images: bool | None = Field(default=None, alias="includeImages")
    include_metadata: bool | None = Field(default=None, alias="includeMetadata")
    wait_for_selector: str | None = Field(default=None, alias="waitForSelector")
    wait_for_timeout: int | None = Field(default=None, alias="waitForTimeout")


class BatchExtractionJob(BaseModel):
    """Batch extraction job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: Environment
    type: Literal["extraction"]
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


class CreateBatchExtractionsRequest(BaseModel):
    """Request to create batch extractions"""
    model_config = ConfigDict(populate_by_name=True)

    urls: list[str]
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    name: str | None = None
    config: BatchExtractionConfig | None = None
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


class ExtractionBatchJobsResponse(BaseModel):
    """Response from listing batch jobs"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[BatchExtractionJob]
    next_cursor: str | None = Field(default=None, alias="nextCursor")


# Schedule types
class ExtractionScheduleConfig(BaseModel):
    """Configuration for scheduled extractions"""
    model_config = ConfigDict(populate_by_name=True)

    mode: ExtractionMode | None = None
    schema_: dict[str, Any] | None = Field(default=None, alias="schema")
    prompt: str | None = None
    include_links: bool | None = Field(default=None, alias="includeLinks")
    include_images: bool | None = Field(default=None, alias="includeImages")
    include_metadata: bool | None = Field(default=None, alias="includeMetadata")
    wait_for_selector: str | None = Field(default=None, alias="waitForSelector")
    wait_for_timeout: int | None = Field(default=None, alias="waitForTimeout")


class ExtractionSchedule(BaseModel):
    """Extraction schedule"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: Environment
    name: str
    url: str
    type: Literal["extraction"]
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


class CreateExtractionScheduleRequest(BaseModel):
    """Request to create extraction schedule"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    url: str
    environment: Environment | None = None
    project_id: str | None = Field(default=None, alias="projectId")
    frequency: ScheduleFrequency | None = None
    config: ExtractionScheduleConfig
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


class UpdateExtractionScheduleRequest(BaseModel):
    """Request to update extraction schedule"""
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


class ExtractionSchedulesResponse(BaseModel):
    """Response from listing schedules"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[ExtractionSchedule]
    next_cursor: str | None = Field(default=None, alias="nextCursor")


# Usage types
class ExtractionUsage(BaseModel):
    """Extraction usage"""
    model_config = ConfigDict(populate_by_name=True)

    period_start: datetime = Field(alias="periodStart")
    period_end: datetime = Field(alias="periodEnd")
    extractions_total: int = Field(alias="extractionsTotal")
    extractions_successful: int = Field(alias="extractionsSuccessful")
    extractions_failed: int = Field(alias="extractionsFailed")
    extraction_credits_used: int = Field(alias="extractionCreditsUsed")
    extraction_tokens_used: int = Field(alias="extractionTokensUsed")


class GetUsageRequest(BaseModel):
    """Request to get usage"""
    model_config = ConfigDict(populate_by_name=True)

    environment: Environment | None = None
    period_start: str | None = Field(default=None, alias="periodStart")
    period_end: str | None = Field(default=None, alias="periodEnd")


class DailyUsageItem(BaseModel):
    """Daily usage item"""
    model_config = ConfigDict(populate_by_name=True)

    date: str
    screenshots: int
    extractions: int
    credits_used: int = Field(alias="creditsUsed")


class GetDailyUsageResponse(BaseModel):
    """Response from getting daily usage"""
    model_config = ConfigDict(populate_by_name=True)

    days: list[DailyUsageItem]
