"""
Shared types used across multiple SDK modules
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

Environment = Literal["sandbox", "production"]
BatchJobStatus = Literal["pending", "processing", "completed", "failed", "cancelled"]
ScheduleFrequency = Literal["hourly", "daily", "weekly", "monthly"]


class PaginatedRequest(BaseModel):
    """Base class for paginated requests"""

    limit: int | None = None
    offset: int | None = None


class PaginatedResponse(BaseModel):
    """Base class for paginated responses"""

    total: int
    limit: int
    offset: int


class GetBatchJobRequest(BaseModel):
    """Request to get a batch job"""

    id: str
    environment: Environment | None = None
    project_id: str | None = None


class ListBatchJobsRequest(BaseModel):
    """Request to list batch jobs"""

    environment: Environment | None = None
    project_id: str | None = None
    status: BatchJobStatus | None = None
    limit: int | None = None
    cursor: str | None = None


class CreateBatchResponse(BaseModel):
    """Response from creating a batch job"""

    id: str
    status: BatchJobStatus
    total_urls: int


class GetScheduleRequest(BaseModel):
    """Request to get a schedule"""

    id: str
    environment: Environment | None = None
    project_id: str | None = None


class ListSchedulesRequest(BaseModel):
    """Request to list schedules"""

    environment: Environment | None = None
    project_id: str | None = None
    is_active: bool | None = None
    limit: int | None = None
    cursor: str | None = None


class CreateScheduleResponse(BaseModel):
    """Response from creating a schedule"""

    id: str
