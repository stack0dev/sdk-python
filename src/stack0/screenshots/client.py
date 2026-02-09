"""
Stack0 Screenshots Client
Capture high-quality screenshots of any webpage
"""

from __future__ import annotations

import asyncio
import time
from typing import TYPE_CHECKING

from .types import (
    BatchScreenshotJob,
    CreateBatchResponse,
    CreateBatchScreenshotsRequest,
    CreateScheduleResponse,
    CreateScreenshotRequest,
    CreateScreenshotResponse,
    CreateScreenshotScheduleRequest,
    GetBatchJobRequest,
    GetScheduleRequest,
    GetScreenshotRequest,
    ListBatchJobsRequest,
    ListSchedulesRequest,
    ListScreenshotsRequest,
    ListScreenshotsResponse,
    Screenshot,
    ScreenshotBatchJobsResponse,
    ScreenshotSchedule,
    ScreenshotSchedulesResponse,
    UpdateScreenshotScheduleRequest,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Screenshots:
    """Synchronous screenshots client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def capture(self, request: CreateScreenshotRequest) -> CreateScreenshotResponse:
        """Capture a screenshot of a URL"""
        data = self._http.post("/webdata/screenshots", request.model_dump(by_alias=True, exclude_none=True))
        return CreateScreenshotResponse.model_validate(data)

    def get(self, request: GetScreenshotRequest) -> Screenshot:
        """Get a screenshot by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/screenshots/{request.id}{'?' + query if query else ''}"
        data = self._http.get(path)
        return Screenshot.model_validate(data)

    def list(self, request: ListScreenshotsRequest | None = None) -> ListScreenshotsResponse:
        """List screenshots with pagination and filters"""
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
        path = f"/webdata/screenshots{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListScreenshotsResponse.model_validate(data)

    def delete(self, request: GetScreenshotRequest) -> dict[str, bool]:
        """Delete a screenshot"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/screenshots/{request.id}{'?' + query if query else ''}"
        data = self._http.delete_with_body(path, {
            "id": request.id,
            "environment": request.environment,
            "projectId": request.project_id,
        })
        return data

    def capture_and_wait(
        self,
        request: CreateScreenshotRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> Screenshot:
        """Capture a screenshot and wait for completion"""
        start_time = time.time()

        response = self.capture(request)

        while time.time() - start_time < timeout:
            screenshot = self.get(GetScreenshotRequest(
                id=response.id,
                environment=request.environment,
                project_id=request.project_id,
            ))

            if screenshot.status in ("completed", "failed"):
                if screenshot.status == "failed":
                    raise Exception(screenshot.error or "Screenshot failed")
                return screenshot

            time.sleep(poll_interval)

        raise Exception("Screenshot timed out")

    # Batch methods
    def batch(self, request: CreateBatchScreenshotsRequest) -> CreateBatchResponse:
        """Create a batch screenshot job for multiple URLs"""
        data = self._http.post("/webdata/batch/screenshots", request.model_dump(by_alias=True, exclude_none=True))
        return CreateBatchResponse.model_validate(data)

    def get_batch_job(self, request: GetBatchJobRequest) -> BatchScreenshotJob:
        """Get a batch job by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/batch/{request.id}{'?' + query if query else ''}"
        data = self._http.get(path)
        return BatchScreenshotJob.model_validate(data)

    def list_batch_jobs(self, request: ListBatchJobsRequest | None = None) -> ScreenshotBatchJobsResponse:
        """List batch jobs with pagination and filters"""
        params: list[str] = ["type=screenshot"]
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
        return ScreenshotBatchJobsResponse.model_validate(data)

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
        request: CreateBatchScreenshotsRequest,
        poll_interval: float = 2.0,
        timeout: float = 300.0,
    ) -> BatchScreenshotJob:
        """Create a batch screenshot job and wait for completion"""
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
    def create_schedule(self, request: CreateScreenshotScheduleRequest) -> CreateScheduleResponse:
        """Create a scheduled screenshot job"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        body["type"] = "screenshot"
        data = self._http.post("/webdata/schedules", body)
        return CreateScheduleResponse.model_validate(data)

    def update_schedule(self, request: UpdateScreenshotScheduleRequest) -> dict[str, bool]:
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

    def get_schedule(self, request: GetScheduleRequest) -> ScreenshotSchedule:
        """Get a schedule by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}{'?' + query if query else ''}"
        data = self._http.get(path)
        return ScreenshotSchedule.model_validate(data)

    def list_schedules(self, request: ListSchedulesRequest | None = None) -> ScreenshotSchedulesResponse:
        """List schedules with pagination and filters"""
        params: list[str] = ["type=screenshot"]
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
        return ScreenshotSchedulesResponse.model_validate(data)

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


class AsyncScreenshots:
    """Asynchronous screenshots client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def capture(self, request: CreateScreenshotRequest) -> CreateScreenshotResponse:
        """Capture a screenshot of a URL"""
        data = await self._http.post("/webdata/screenshots", request.model_dump(by_alias=True, exclude_none=True))
        return CreateScreenshotResponse.model_validate(data)

    async def get(self, request: GetScreenshotRequest) -> Screenshot:
        """Get a screenshot by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/screenshots/{request.id}{'?' + query if query else ''}"
        data = await self._http.get(path)
        return Screenshot.model_validate(data)

    async def list(self, request: ListScreenshotsRequest | None = None) -> ListScreenshotsResponse:
        """List screenshots with pagination and filters"""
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
        path = f"/webdata/screenshots{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListScreenshotsResponse.model_validate(data)

    async def delete(self, request: GetScreenshotRequest) -> dict[str, bool]:
        """Delete a screenshot"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/screenshots/{request.id}{'?' + query if query else ''}"
        data = await self._http.delete_with_body(path, {
            "id": request.id,
            "environment": request.environment,
            "projectId": request.project_id,
        })
        return data

    async def capture_and_wait(
        self,
        request: CreateScreenshotRequest,
        poll_interval: float = 1.0,
        timeout: float = 60.0,
    ) -> Screenshot:
        """Capture a screenshot and wait for completion"""
        start_time = time.time()

        response = await self.capture(request)

        while time.time() - start_time < timeout:
            screenshot = await self.get(GetScreenshotRequest(
                id=response.id,
                environment=request.environment,
                project_id=request.project_id,
            ))

            if screenshot.status in ("completed", "failed"):
                if screenshot.status == "failed":
                    raise Exception(screenshot.error or "Screenshot failed")
                return screenshot

            await asyncio.sleep(poll_interval)

        raise Exception("Screenshot timed out")

    # Batch methods
    async def batch(self, request: CreateBatchScreenshotsRequest) -> CreateBatchResponse:
        """Create a batch screenshot job for multiple URLs"""
        data = await self._http.post("/webdata/batch/screenshots", request.model_dump(by_alias=True, exclude_none=True))
        return CreateBatchResponse.model_validate(data)

    async def get_batch_job(self, request: GetBatchJobRequest) -> BatchScreenshotJob:
        """Get a batch job by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/batch/{request.id}{'?' + query if query else ''}"
        data = await self._http.get(path)
        return BatchScreenshotJob.model_validate(data)

    async def list_batch_jobs(self, request: ListBatchJobsRequest | None = None) -> ScreenshotBatchJobsResponse:
        """List batch jobs with pagination and filters"""
        params: list[str] = ["type=screenshot"]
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
        data = await self._http.get(path)
        return ScreenshotBatchJobsResponse.model_validate(data)

    async def cancel_batch_job(self, request: GetBatchJobRequest) -> dict[str, bool]:
        """Cancel a batch job"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/batch/{request.id}/cancel{'?' + query if query else ''}"
        data = await self._http.post(path, {})
        return data

    async def batch_and_wait(
        self,
        request: CreateBatchScreenshotsRequest,
        poll_interval: float = 2.0,
        timeout: float = 300.0,
    ) -> BatchScreenshotJob:
        """Create a batch screenshot job and wait for completion"""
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
    async def create_schedule(self, request: CreateScreenshotScheduleRequest) -> CreateScheduleResponse:
        """Create a scheduled screenshot job"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        body["type"] = "screenshot"
        data = await self._http.post("/webdata/schedules", body)
        return CreateScheduleResponse.model_validate(data)

    async def get_schedule(self, request: GetScheduleRequest) -> ScreenshotSchedule:
        """Get a schedule by ID"""
        params: list[str] = []
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.project_id:
            params.append(f"projectId={request.project_id}")

        query = "&".join(params)
        path = f"/webdata/schedules/{request.id}{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ScreenshotSchedule.model_validate(data)

    async def list_schedules(self, request: ListSchedulesRequest | None = None) -> ScreenshotSchedulesResponse:
        """List schedules with pagination and filters"""
        params: list[str] = ["type=screenshot"]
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
        return ScreenshotSchedulesResponse.model_validate(data)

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
