"""
Stack0 AI Extraction Client
Extract structured data from any webpage using AI
"""

from __future__ import annotations

import asyncio
import time
from typing import TYPE_CHECKING

from .types import (
    BatchExtractionJob,
    CreateBatchExtractionsRequest,
    CreateBatchResponse,
    CreateExtractionRequest,
    CreateExtractionResponse,
    CreateExtractionScheduleRequest,
    CreateScheduleResponse,
    ExtractionBatchJobsResponse,
    ExtractionResult,
    ExtractionSchedule,
    ExtractionSchedulesResponse,
    ExtractionUsage,
    GetBatchJobRequest,
    GetDailyUsageResponse,
    GetExtractionRequest,
    GetScheduleRequest,
    GetUsageRequest,
    ListBatchJobsRequest,
    ListExtractionsRequest,
    ListExtractionsResponse,
    ListSchedulesRequest,
    UpdateExtractionScheduleRequest,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Extraction:
    """Synchronous extraction client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def extract(self, request: CreateExtractionRequest) -> CreateExtractionResponse:
        """Extract content from a URL"""
        data = self._http.post("/webdata/extractions", request.model_dump(by_alias=True, exclude_none=True))
        return CreateExtractionResponse.model_validate(data)

    def get(self, request: GetExtractionRequest) -> ExtractionResult:
        """Get an extraction by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/extractions/{request.id}{'?' + query if query else ''}"
        data = self._http.get(path)
        return ExtractionResult.model_validate(data)

    def list(self, request: ListExtractionsRequest | None = None) -> ListExtractionsResponse:
        """List extractions with pagination and filters"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.status:
                params.append(f"status={request.status}")
            if request.url:
                params.append(f"url={request.url}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/webdata/extractions{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListExtractionsResponse.model_validate(data)

    def delete(self, request: GetExtractionRequest) -> dict[str, bool]:
        """Delete an extraction"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/extractions/{request.id}{'?' + query if query else ''}"
        data = self._http.delete_with_body(path, {
            "id": request.id,
            "environment": request.environment,
            "projectId": request.project_id,
        })
        return data

    def extract_and_wait(
        self,
        request: CreateExtractionRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> ExtractionResult:
        """Extract content and wait for completion"""
        start_time = time.time()

        response = self.extract(request)

        while time.time() - start_time < timeout:
            extraction = self.get(GetExtractionRequest(
                id=response.id,
                environment=request.environment,
                project_id=request.project_id,
            ))

            if extraction.status in ("completed", "failed"):
                if extraction.status == "failed":
                    raise Exception(extraction.error or "Extraction failed")
                return extraction

            time.sleep(poll_interval)

        raise Exception("Extraction timed out")

    # Batch methods
    def batch(self, request: CreateBatchExtractionsRequest) -> CreateBatchResponse:
        """Create a batch extraction job for multiple URLs"""
        data = self._http.post("/webdata/batch/extractions", request.model_dump(by_alias=True, exclude_none=True))
        return CreateBatchResponse.model_validate(data)

    def get_batch_job(self, request: GetBatchJobRequest) -> BatchExtractionJob:
        """Get a batch job by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/batch/{request.id}{'?' + query if query else ''}"
        data = self._http.get(path)
        return BatchExtractionJob.model_validate(data)

    def list_batch_jobs(self, request: ListBatchJobsRequest | None = None) -> ExtractionBatchJobsResponse:
        """List batch jobs with pagination and filters"""
        params: list[str] = ["type=extraction"]
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.status:
                params.append(f"status={request.status}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/webdata/batch{'?' + query if query else ''}"
        data = self._http.get(path)
        return ExtractionBatchJobsResponse.model_validate(data)

    def cancel_batch_job(self, request: GetBatchJobRequest) -> dict[str, bool]:
        """Cancel a batch job"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/batch/{request.id}/cancel{'?' + query if query else ''}"
        data = self._http.post(path, {})
        return data

    def batch_and_wait(
        self,
        request: CreateBatchExtractionsRequest,
        poll_interval: float = 2.0,
        timeout: float = 300.0,
    ) -> BatchExtractionJob:
        """Create a batch extraction job and wait for completion"""
        start_time = time.time()

        response = self.batch(request)

        while time.time() - start_time < timeout:
            job = self.get_batch_job(GetBatchJobRequest(
                id=response.id,
                environment=request.environment,
                project_id=request.project_id,
            ))

            if job.status in ("completed", "failed", "cancelled"):
                return job

            time.sleep(poll_interval)

        raise Exception("Batch job timed out")

    # Schedule methods
    def create_schedule(self, request: CreateExtractionScheduleRequest) -> CreateScheduleResponse:
        """Create a scheduled extraction job"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        body["type"] = "extraction"
        data = self._http.post("/webdata/schedules", body)
        return CreateScheduleResponse.model_validate(data)

    def update_schedule(self, request: UpdateExtractionScheduleRequest) -> dict[str, bool]:
        """Update a schedule"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}{'?' + query if query else ''}"
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id", "environment", "project_id"})
        data = self._http.post(path, body)
        return data

    def get_schedule(self, request: GetScheduleRequest) -> ExtractionSchedule:
        """Get a schedule by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}{'?' + query if query else ''}"
        data = self._http.get(path)
        return ExtractionSchedule.model_validate(data)

    def list_schedules(self, request: ListSchedulesRequest | None = None) -> ExtractionSchedulesResponse:
        """List schedules with pagination and filters"""
        params: list[str] = ["type=extraction"]
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.is_active is not None:
                params.append(f"isActive={str(request.is_active).lower()}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/webdata/schedules{'?' + query if query else ''}"
        data = self._http.get(path)
        return ExtractionSchedulesResponse.model_validate(data)

    def delete_schedule(self, request: GetScheduleRequest) -> dict[str, bool]:
        """Delete a schedule"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}{'?' + query if query else ''}"
        data = self._http.delete_with_body(path, {
            "id": request.id,
            "environment": request.environment,
            "projectId": request.project_id,
        })
        return data

    def toggle_schedule(self, request: GetScheduleRequest) -> dict[str, bool]:
        """Toggle a schedule on or off"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}/toggle{'?' + query if query else ''}"
        data = self._http.post(path, {})
        return data

    # Usage methods
    def get_usage(self, request: GetUsageRequest | None = None) -> ExtractionUsage:
        """Get usage statistics"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.period_start:
                params.append(f"periodStart={request.period_start}")
            if request.period_end:
                params.append(f"periodEnd={request.period_end}")

        query = "&".join(params)
        path = f"/webdata/usage{'?' + query if query else ''}"
        data = self._http.get(path)
        return ExtractionUsage.model_validate(data)

    def get_usage_daily(self, request: GetUsageRequest | None = None) -> GetDailyUsageResponse:
        """Get daily usage breakdown"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.period_start:
                params.append(f"periodStart={request.period_start}")
            if request.period_end:
                params.append(f"periodEnd={request.period_end}")

        query = "&".join(params)
        path = f"/webdata/usage/daily{'?' + query if query else ''}"
        data = self._http.get(path)
        return GetDailyUsageResponse.model_validate(data)


class AsyncExtraction:
    """Asynchronous extraction client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def extract(self, request: CreateExtractionRequest) -> CreateExtractionResponse:
        """Extract content from a URL"""
        data = await self._http.post("/webdata/extractions", request.model_dump(by_alias=True, exclude_none=True))
        return CreateExtractionResponse.model_validate(data)

    async def get(self, request: GetExtractionRequest) -> ExtractionResult:
        """Get an extraction by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/extractions/{request.id}{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ExtractionResult.model_validate(data)

    async def list(self, request: ListExtractionsRequest | None = None) -> ListExtractionsResponse:
        """List extractions with pagination and filters"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.status:
                params.append(f"status={request.status}")
            if request.url:
                params.append(f"url={request.url}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/webdata/extractions{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListExtractionsResponse.model_validate(data)

    async def delete(self, request: GetExtractionRequest) -> dict[str, bool]:
        """Delete an extraction"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/extractions/{request.id}{'?' + query if query else ''}"
        data = await self._http.delete_with_body(path, {
            "id": request.id,
            "environment": request.environment,
            "projectId": request.project_id,
        })
        return data

    async def extract_and_wait(
        self,
        request: CreateExtractionRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> ExtractionResult:
        """Extract content and wait for completion"""
        start_time = time.time()

        response = await self.extract(request)

        while time.time() - start_time < timeout:
            extraction = await self.get(GetExtractionRequest(
                id=response.id,
                environment=request.environment,
                project_id=request.project_id,
            ))

            if extraction.status in ("completed", "failed"):
                if extraction.status == "failed":
                    raise Exception(extraction.error or "Extraction failed")
                return extraction

            await asyncio.sleep(poll_interval)

        raise Exception("Extraction timed out")

    # Batch methods
    async def batch(self, request: CreateBatchExtractionsRequest) -> CreateBatchResponse:
        """Create a batch extraction job for multiple URLs"""
        data = await self._http.post("/webdata/batch/extractions", request.model_dump(by_alias=True, exclude_none=True))
        return CreateBatchResponse.model_validate(data)

    async def get_batch_job(self, request: GetBatchJobRequest) -> BatchExtractionJob:
        """Get a batch job by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/batch/{request.id}{'?' + query if query else ''}"
        data = await self._http.get(path)
        return BatchExtractionJob.model_validate(data)

    async def batch_and_wait(
        self,
        request: CreateBatchExtractionsRequest,
        poll_interval: float = 2.0,
        timeout: float = 300.0,
    ) -> BatchExtractionJob:
        """Create a batch extraction job and wait for completion"""
        start_time = time.time()

        response = await self.batch(request)

        while time.time() - start_time < timeout:
            job = await self.get_batch_job(GetBatchJobRequest(
                id=response.id,
                environment=request.environment,
                project_id=request.project_id,
            ))

            if job.status in ("completed", "failed", "cancelled"):
                return job

            await asyncio.sleep(poll_interval)

        raise Exception("Batch job timed out")

    # Schedule methods
    async def create_schedule(self, request: CreateExtractionScheduleRequest) -> CreateScheduleResponse:
        """Create a scheduled extraction job"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        body["type"] = "extraction"
        data = await self._http.post("/webdata/schedules", body)
        return CreateScheduleResponse.model_validate(data)

    async def get_schedule(self, request: GetScheduleRequest) -> ExtractionSchedule:
        """Get a schedule by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ExtractionSchedule.model_validate(data)

    async def list_schedules(self, request: ListSchedulesRequest | None = None) -> ExtractionSchedulesResponse:
        """List schedules with pagination and filters"""
        params: list[str] = ["type=extraction"]
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.is_active is not None:
                params.append(f"isActive={str(request.is_active).lower()}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/webdata/schedules{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ExtractionSchedulesResponse.model_validate(data)

    async def toggle_schedule(self, request: GetScheduleRequest) -> dict[str, bool]:
        """Toggle a schedule on or off"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}/toggle{'?' + query if query else ''}"
        data = await self._http.post(path, {})
        return data

    # Usage methods
    async def get_usage(self, request: GetUsageRequest | None = None) -> ExtractionUsage:
        """Get usage statistics"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.period_start:
                params.append(f"periodStart={request.period_start}")
            if request.period_end:
                params.append(f"periodEnd={request.period_end}")

        query = "&".join(params)
        path = f"/webdata/usage{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ExtractionUsage.model_validate(data)

    async def get_usage_daily(self, request: GetUsageRequest | None = None) -> GetDailyUsageResponse:
        """Get daily usage breakdown"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.period_start:
                params.append(f"periodStart={request.period_start}")
            if request.period_end:
                params.append(f"periodEnd={request.period_end}")

        query = "&".join(params)
        path = f"/webdata/usage/daily{'?' + query if query else ''}"
        data = await self._http.get(path)
        return GetDailyUsageResponse.model_validate(data)
