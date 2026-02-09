"""
Tests for the Screenshots module
"""

from __future__ import annotations

from unittest.mock import patch

import pytest

from stack0.screenshots import AsyncScreenshots, Screenshots
from stack0.screenshots.types import (
    CreateBatchScreenshotsRequest,
    CreateScreenshotRequest,
    CreateScreenshotScheduleRequest,
    GetBatchJobRequest,
    GetScheduleRequest,
    GetScreenshotRequest,
    ListBatchJobsRequest,
    ListSchedulesRequest,
    ListScreenshotsRequest,
    UpdateScreenshotScheduleRequest,
)
from tests.conftest import MockAsyncHTTPClient, MockHTTPClient


class TestScreenshots:
    """Tests for synchronous Screenshots client"""

    def test_capture_screenshot(self) -> None:
        """Test capturing a screenshot"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/screenshots": {
                "id": "ss_123",
                "status": "pending",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.capture(CreateScreenshotRequest(
            url="https://example.com",
            format="png",
            full_page=True,
        ))

        assert response.id == "ss_123"
        assert response.status == "pending"
        assert len(mock_http.requests) == 1
        body = mock_http.requests[0]["body"]
        assert body["url"] == "https://example.com"
        assert body["format"] == "png"
        assert body["fullPage"] is True

    def test_get_screenshot(self) -> None:
        """Test getting a screenshot by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/screenshots/ss_123": {
                "id": "ss_123",
                "organizationId": "org_1",
                "projectId": None,
                "environment": "production",
                "url": "https://example.com",
                "format": "png",
                "quality": 90,
                "fullPage": True,
                "deviceType": "desktop",
                "viewportWidth": 1920,
                "viewportHeight": 1080,
                "status": "completed",
                "imageUrl": "https://cdn.stack0.dev/ss_123.png",
                "imageSize": 102400,
                "imageWidth": 1920,
                "imageHeight": 1080,
                "error": None,
                "processingTimeMs": 1500,
                "metadata": None,
                "createdAt": "2024-01-15T10:00:00Z",
                "completedAt": "2024-01-15T10:00:01Z",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        screenshot = screenshots.get(GetScreenshotRequest(id="ss_123"))

        assert screenshot.id == "ss_123"
        assert screenshot.status == "completed"
        assert screenshot.image_url == "https://cdn.stack0.dev/ss_123.png"
        assert screenshot.full_page is True

    def test_get_screenshot_with_environment(self) -> None:
        """Test getting a screenshot with environment filter"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/screenshots/ss_123?environment=production": {
                "id": "ss_123",
                "organizationId": "org_1",
                "environment": "production",
                "url": "https://example.com",
                "format": "png",
                "fullPage": False,
                "deviceType": "desktop",
                "status": "completed",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        screenshot = screenshots.get(GetScreenshotRequest(
            id="ss_123",
            environment="production",
        ))

        assert screenshot.id == "ss_123"
        assert screenshot.environment == "production"

    def test_list_screenshots(self) -> None:
        """Test listing screenshots"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/screenshots?environment=production&status=completed&limit=10": {
                "items": [
                    {
                        "id": "ss_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "url": "https://example.com",
                        "format": "png",
                        "fullPage": False,
                        "deviceType": "desktop",
                        "status": "completed",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                    {
                        "id": "ss_2",
                        "organizationId": "org_1",
                        "environment": "production",
                        "url": "https://example.org",
                        "format": "jpeg",
                        "fullPage": True,
                        "deviceType": "mobile",
                        "status": "completed",
                        "createdAt": "2024-01-15T11:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.list(ListScreenshotsRequest(
            environment="production",
            status="completed",
            limit=10,
        ))

        assert len(response.items) == 2
        assert response.items[0].id == "ss_1"
        assert response.items[1].id == "ss_2"

    def test_delete_screenshot(self) -> None:
        """Test deleting a screenshot"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/webdata/screenshots/ss_123": {"success": True}
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        result = screenshots.delete(GetScreenshotRequest(id="ss_123"))

        assert result["success"] is True

    def test_capture_with_options(self) -> None:
        """Test capturing with all options"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/screenshots": {
                "id": "ss_456",
                "status": "pending",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.capture(CreateScreenshotRequest(
            url="https://example.com",
            format="webp",
            quality=85,
            full_page=True,
            device_type="mobile",
            viewport_width=375,
            viewport_height=812,
            block_ads=True,
            block_cookie_banners=True,
            dark_mode=True,
            wait_for_selector=".loaded",
            wait_for_timeout=5000,
        ))

        assert response.id == "ss_456"
        body = mock_http.requests[0]["body"]
        assert body["format"] == "webp"
        assert body["quality"] == 85
        assert body["deviceType"] == "mobile"
        assert body["blockAds"] is True
        assert body["darkMode"] is True


class TestScreenshotsCaptureAndWait:
    """Tests for capture_and_wait polling functionality"""

    def test_capture_and_wait_immediate_completion(self) -> None:
        """Test capture_and_wait when screenshot completes immediately"""
        call_count = [0]

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/screenshots" in path:
                return {"id": "ss_123", "status": "pending"}
            if method == "GET" and "/webdata/screenshots/ss_123" in path:
                call_count[0] += 1
                return {
                    "id": "ss_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com",
                    "format": "png",
                    "fullPage": False,
                    "deviceType": "desktop",
                    "status": "completed",
                    "imageUrl": "https://cdn.stack0.dev/ss_123.png",
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        screenshots = Screenshots(mock_http)  # type: ignore

        screenshot = screenshots.capture_and_wait(
            CreateScreenshotRequest(url="https://example.com"),
            poll_interval=0.01,
            timeout=1.0,
        )

        assert screenshot.status == "completed"
        assert call_count[0] == 1

    def test_capture_and_wait_delayed_completion(self) -> None:
        """Test capture_and_wait with multiple polls"""
        call_count = [0]

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/screenshots" in path:
                return {"id": "ss_123", "status": "pending"}
            if method == "GET" and "/webdata/screenshots/ss_123" in path:
                call_count[0] += 1
                status = "completed" if call_count[0] >= 3 else "processing"
                return {
                    "id": "ss_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com",
                    "format": "png",
                    "fullPage": False,
                    "deviceType": "desktop",
                    "status": status,
                    "imageUrl": "https://cdn.stack0.dev/ss_123.png" if status == "completed" else None,
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        screenshots = Screenshots(mock_http)  # type: ignore

        with patch("time.sleep"):  # Skip actual sleep
            screenshot = screenshots.capture_and_wait(
                CreateScreenshotRequest(url="https://example.com"),
                poll_interval=0.01,
                timeout=10.0,
            )

        assert screenshot.status == "completed"
        assert call_count[0] == 3

    def test_capture_and_wait_failure(self) -> None:
        """Test capture_and_wait when screenshot fails"""

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/screenshots" in path:
                return {"id": "ss_123", "status": "pending"}
            if method == "GET" and "/webdata/screenshots/ss_123" in path:
                return {
                    "id": "ss_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com",
                    "format": "png",
                    "fullPage": False,
                    "deviceType": "desktop",
                    "status": "failed",
                    "error": "Page not found",
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        screenshots = Screenshots(mock_http)  # type: ignore

        with pytest.raises(Exception, match="Page not found"):
            screenshots.capture_and_wait(
                CreateScreenshotRequest(url="https://example.com"),
                poll_interval=0.01,
                timeout=1.0,
            )

    def test_capture_and_wait_timeout(self) -> None:
        """Test capture_and_wait timeout"""

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/screenshots" in path:
                return {"id": "ss_123", "status": "pending"}
            if method == "GET" and "/webdata/screenshots/ss_123" in path:
                return {
                    "id": "ss_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com",
                    "format": "png",
                    "fullPage": False,
                    "deviceType": "desktop",
                    "status": "processing",  # Never completes
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        screenshots = Screenshots(mock_http)  # type: ignore

        with pytest.raises(Exception, match="timed out"):
            screenshots.capture_and_wait(
                CreateScreenshotRequest(url="https://example.com"),
                poll_interval=0.01,
                timeout=0.05,  # Very short timeout
            )


class TestBatchScreenshots:
    """Tests for batch screenshot operations"""

    def test_create_batch(self) -> None:
        """Test creating a batch job"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/batch/screenshots": {
                "id": "batch_123",
                "status": "pending",
                "totalUrls": 5,
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.batch(CreateBatchScreenshotsRequest(
            urls=["https://example.com", "https://example.org"],
            format="png",
        ))

        assert response.id == "batch_123"
        assert response.status == "pending"

    def test_get_batch_job(self) -> None:
        """Test getting a batch job"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/batch/batch_123": {
                "id": "batch_123",
                "organizationId": "org_1",
                "environment": "production",
                "status": "completed",
                "type": "screenshot",
                "totalUrls": 2,
                "processedUrls": 2,
                "failedUrls": 0,
                "config": {},
                "createdAt": "2024-01-15T10:00:00Z",
                "completedAt": "2024-01-15T10:01:00Z",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        job = screenshots.get_batch_job(GetBatchJobRequest(id="batch_123"))

        assert job.id == "batch_123"
        assert job.status == "completed"
        assert job.processed_urls == 2

    def test_list_batch_jobs(self) -> None:
        """Test listing batch jobs"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/batch?type=screenshot": {
                "items": [
                    {
                        "id": "batch_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "status": "completed",
                        "type": "screenshot",
                        "totalUrls": 5,
                        "processedUrls": 5,
                        "failedUrls": 0,
                        "config": {},
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.list_batch_jobs()

        assert len(response.items) == 1
        assert response.items[0].status == "completed"

    def test_cancel_batch_job(self) -> None:
        """Test cancelling a batch job"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/batch/batch_123/cancel": {"success": True}
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        result = screenshots.cancel_batch_job(GetBatchJobRequest(id="batch_123"))

        assert result["success"] is True


class TestScreenshotSchedules:
    """Tests for screenshot schedule operations"""

    def test_create_schedule(self) -> None:
        """Test creating a schedule"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/schedules": {
                "id": "schedule_123",
                "status": "active",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.create_schedule(CreateScreenshotScheduleRequest(
            url="https://example.com",
            frequency="daily",
            format="png",
        ))

        assert response.id == "schedule_123"

    def test_get_schedule(self) -> None:
        """Test getting a schedule"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/schedules/schedule_123": {
                "id": "schedule_123",
                "organizationId": "org_1",
                "environment": "production",
                "type": "screenshot",
                "isActive": True,
                "frequency": "daily",
                "config": {
                    "url": "https://example.com",
                    "format": "png",
                },
                "lastRunAt": None,
                "nextRunAt": "2024-01-16T10:00:00Z",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        schedule = screenshots.get_schedule(GetScheduleRequest(id="schedule_123"))

        assert schedule.id == "schedule_123"
        assert schedule.is_active is True

    def test_list_schedules(self) -> None:
        """Test listing schedules"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/schedules?type=screenshot&isActive=true": {
                "items": [
                    {
                        "id": "schedule_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "type": "screenshot",
                        "isActive": True,
                        "frequency": "daily",
                        "config": {},
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        response = screenshots.list_schedules(ListSchedulesRequest(is_active=True))

        assert len(response.items) == 1

    def test_update_schedule(self) -> None:
        """Test updating a schedule"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/schedules/schedule_123": {"success": True}
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        result = screenshots.update_schedule(UpdateScreenshotScheduleRequest(
            id="schedule_123",
            frequency="weekly",
        ))

        assert result["success"] is True

    def test_delete_schedule(self) -> None:
        """Test deleting a schedule"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/webdata/schedules/schedule_123": {"success": True}
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        result = screenshots.delete_schedule(GetScheduleRequest(id="schedule_123"))

        assert result["success"] is True

    def test_toggle_schedule(self) -> None:
        """Test toggling a schedule"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/schedules/schedule_123/toggle": {"success": True}
        })
        screenshots = Screenshots(mock_http)  # type: ignore

        result = screenshots.toggle_schedule(GetScheduleRequest(id="schedule_123"))

        assert result["success"] is True


class TestAsyncScreenshots:
    """Tests for async Screenshots client"""

    @pytest.mark.asyncio
    async def test_capture_screenshot(self) -> None:
        """Test capturing a screenshot asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/webdata/screenshots": {
                "id": "ss_async_123",
                "status": "pending",
            }
        })
        screenshots = AsyncScreenshots(mock_http)  # type: ignore

        response = await screenshots.capture(CreateScreenshotRequest(
            url="https://example.com",
        ))

        assert response.id == "ss_async_123"
        assert response.status == "pending"

    @pytest.mark.asyncio
    async def test_get_screenshot(self) -> None:
        """Test getting a screenshot asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/webdata/screenshots/ss_async_123": {
                "id": "ss_async_123",
                "organizationId": "org_1",
                "environment": "production",
                "url": "https://example.com",
                "format": "png",
                "fullPage": False,
                "deviceType": "desktop",
                "status": "completed",
                "imageUrl": "https://cdn.stack0.dev/ss_async_123.png",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        screenshots = AsyncScreenshots(mock_http)  # type: ignore

        screenshot = await screenshots.get(GetScreenshotRequest(id="ss_async_123"))

        assert screenshot.id == "ss_async_123"
        assert screenshot.status == "completed"

    @pytest.mark.asyncio
    async def test_list_screenshots(self) -> None:
        """Test listing screenshots asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/webdata/screenshots": {
                "items": [
                    {
                        "id": "ss_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "url": "https://example.com",
                        "format": "png",
                        "fullPage": False,
                        "deviceType": "desktop",
                        "status": "completed",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        screenshots = AsyncScreenshots(mock_http)  # type: ignore

        response = await screenshots.list()

        assert len(response.items) == 1

    @pytest.mark.asyncio
    async def test_batch(self) -> None:
        """Test creating a batch job asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/webdata/batch/screenshots": {
                "id": "batch_async_123",
                "status": "pending",
                "totalUrls": 3,
            }
        })
        screenshots = AsyncScreenshots(mock_http)  # type: ignore

        response = await screenshots.batch(CreateBatchScreenshotsRequest(
            urls=["https://example.com", "https://example.org"],
            format="png",
        ))

        assert response.id == "batch_async_123"

    @pytest.mark.asyncio
    async def test_capture_and_wait(self) -> None:
        """Test async capture_and_wait"""
        call_count = [0]

        async def mock_get(path: str):
            if "/webdata/screenshots/ss_123" in path:
                call_count[0] += 1
                return {
                    "id": "ss_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com",
                    "format": "png",
                    "fullPage": False,
                    "deviceType": "desktop",
                    "status": "completed",
                    "imageUrl": "https://cdn.stack0.dev/ss_123.png",
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        async def mock_post(path: str, body=None):
            if "/webdata/screenshots" in path:
                return {"id": "ss_123", "status": "pending"}
            return {"success": True}

        mock_http = MockAsyncHTTPClient()
        mock_http.get = mock_get  # type: ignore
        mock_http.post = mock_post  # type: ignore
        screenshots = AsyncScreenshots(mock_http)  # type: ignore

        screenshot = await screenshots.capture_and_wait(
            CreateScreenshotRequest(url="https://example.com"),
            poll_interval=0.01,
            timeout=1.0,
        )

        assert screenshot.status == "completed"
        assert call_count[0] >= 1
