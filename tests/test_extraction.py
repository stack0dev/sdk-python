"""
Tests for the Extraction module
"""

from __future__ import annotations

from unittest.mock import patch

import pytest

from stack0.extraction import AsyncExtraction, Extraction
from stack0.extraction.types import (
    CreateBatchExtractionsRequest,
    CreateExtractionRequest,
    CreateExtractionScheduleRequest,
    GetBatchJobRequest,
    GetExtractionRequest,
    GetScheduleRequest,
    GetUsageRequest,
    ListBatchJobsRequest,
    ListExtractionsRequest,
    ListSchedulesRequest,
    UpdateExtractionScheduleRequest,
)
from tests.conftest import MockAsyncHTTPClient, MockHTTPClient


class TestExtraction:
    """Tests for synchronous Extraction client"""

    def test_extract(self) -> None:
        """Test extracting content from a URL"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/extractions": {
                "id": "ext_123",
                "status": "pending",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.extract(CreateExtractionRequest(
            url="https://example.com/article",
            mode="markdown",
        ))

        assert response.id == "ext_123"
        assert response.status == "pending"
        body = mock_http.requests[0]["body"]
        assert body["url"] == "https://example.com/article"
        assert body["mode"] == "markdown"

    def test_get_extraction(self) -> None:
        """Test getting an extraction by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/extractions/ext_123": {
                "id": "ext_123",
                "organizationId": "org_1",
                "projectId": None,
                "environment": "production",
                "url": "https://example.com/article",
                "mode": "markdown",
                "status": "completed",
                "extractedData": None,
                "markdown": "# Hello World\n\nThis is the content.",
                "rawHtml": None,
                "pageMetadata": {
                    "title": "Hello World",
                    "description": "A test article",
                    "ogImage": "https://example.com/og.png",
                },
                "error": None,
                "processingTimeMs": 2500,
                "tokensUsed": 150,
                "metadata": None,
                "createdAt": "2024-01-15T10:00:00Z",
                "completedAt": "2024-01-15T10:00:03Z",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.get(GetExtractionRequest(id="ext_123"))

        assert result.id == "ext_123"
        assert result.status == "completed"
        assert result.markdown == "# Hello World\n\nThis is the content."
        assert result.page_metadata is not None
        assert result.page_metadata.title == "Hello World"

    def test_get_extraction_with_environment(self) -> None:
        """Test getting an extraction with environment filter"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/extractions/ext_123?environment=production": {
                "id": "ext_123",
                "organizationId": "org_1",
                "environment": "production",
                "url": "https://example.com/article",
                "mode": "markdown",
                "status": "completed",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.get(GetExtractionRequest(
            id="ext_123",
            environment="production",
        ))

        assert result.id == "ext_123"
        assert result.environment == "production"

    def test_list_extractions(self) -> None:
        """Test listing extractions"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/extractions?environment=production&limit=10": {
                "items": [
                    {
                        "id": "ext_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "url": "https://example.com/page1",
                        "mode": "markdown",
                        "status": "completed",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                    {
                        "id": "ext_2",
                        "organizationId": "org_1",
                        "environment": "production",
                        "url": "https://example.com/page2",
                        "mode": "schema",
                        "status": "completed",
                        "createdAt": "2024-01-15T11:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.list(ListExtractionsRequest(
            environment="production",
            limit=10,
        ))

        assert len(response.items) == 2
        assert response.items[0].id == "ext_1"

    def test_delete_extraction(self) -> None:
        """Test deleting an extraction"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/webdata/extractions/ext_123": {"success": True}
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.delete(GetExtractionRequest(id="ext_123"))

        assert result["success"] is True

    def test_extract_with_schema(self) -> None:
        """Test extracting with a schema"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/extractions": {
                "id": "ext_456",
                "status": "pending",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.extract(CreateExtractionRequest(
            url="https://example.com/product",
            mode="schema",
            schema_={
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "price": {"type": "number"},
                    "description": {"type": "string"},
                },
            },
            prompt="Extract the product information",
        ))

        assert response.id == "ext_456"
        body = mock_http.requests[0]["body"]
        assert body["mode"] == "schema"
        assert body["schema"]["properties"]["title"]["type"] == "string"
        assert body["prompt"] == "Extract the product information"


class TestExtractionExtractAndWait:
    """Tests for extract_and_wait polling functionality"""

    def test_extract_and_wait_immediate_completion(self) -> None:
        """Test extract_and_wait when extraction completes immediately"""
        call_count = [0]

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/extractions" in path:
                return {"id": "ext_123", "status": "pending"}
            if method == "GET" and "/webdata/extractions/ext_123" in path:
                call_count[0] += 1
                return {
                    "id": "ext_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com/article",
                    "mode": "markdown",
                    "status": "completed",
                    "markdown": "# Extracted Content",
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.extract_and_wait(
            CreateExtractionRequest(url="https://example.com/article", mode="markdown"),
            poll_interval=0.01,
            timeout=1.0,
        )

        assert result.status == "completed"
        assert call_count[0] == 1

    def test_extract_and_wait_delayed_completion(self) -> None:
        """Test extract_and_wait with multiple polls"""
        call_count = [0]

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/extractions" in path:
                return {"id": "ext_123", "status": "pending"}
            if method == "GET" and "/webdata/extractions/ext_123" in path:
                call_count[0] += 1
                status = "completed" if call_count[0] >= 3 else "processing"
                return {
                    "id": "ext_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com/article",
                    "mode": "markdown",
                    "status": status,
                    "markdown": "# Extracted Content" if status == "completed" else None,
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        extraction = Extraction(mock_http)  # type: ignore

        with patch("time.sleep"):  # Skip actual sleep
            result = extraction.extract_and_wait(
                CreateExtractionRequest(url="https://example.com/article", mode="markdown"),
                poll_interval=0.01,
                timeout=10.0,
            )

        assert result.status == "completed"
        assert call_count[0] == 3

    def test_extract_and_wait_failure(self) -> None:
        """Test extract_and_wait when extraction fails"""

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/extractions" in path:
                return {"id": "ext_123", "status": "pending"}
            if method == "GET" and "/webdata/extractions/ext_123" in path:
                return {
                    "id": "ext_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com/article",
                    "mode": "markdown",
                    "status": "failed",
                    "error": "Page could not be loaded",
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        extraction = Extraction(mock_http)  # type: ignore

        with pytest.raises(Exception, match="Page could not be loaded"):
            extraction.extract_and_wait(
                CreateExtractionRequest(url="https://example.com/article", mode="markdown"),
                poll_interval=0.01,
                timeout=1.0,
            )

    def test_extract_and_wait_timeout(self) -> None:
        """Test extract_and_wait timeout"""

        def mock_get_response(method: str, path: str) -> dict:
            if method == "POST" and "/webdata/extractions" in path:
                return {"id": "ext_123", "status": "pending"}
            if method == "GET" and "/webdata/extractions/ext_123" in path:
                return {
                    "id": "ext_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com/article",
                    "mode": "markdown",
                    "status": "processing",  # Never completes
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        mock_http = MockHTTPClient()
        mock_http._get_response = mock_get_response  # type: ignore
        extraction = Extraction(mock_http)  # type: ignore

        with pytest.raises(Exception, match="timed out"):
            extraction.extract_and_wait(
                CreateExtractionRequest(url="https://example.com/article", mode="markdown"),
                poll_interval=0.01,
                timeout=0.05,  # Very short timeout
            )


class TestBatchExtraction:
    """Tests for batch extraction operations"""

    def test_create_batch(self) -> None:
        """Test creating a batch job"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/batch/extractions": {
                "id": "batch_123",
                "status": "pending",
                "totalUrls": 5,
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.batch(CreateBatchExtractionsRequest(
            urls=["https://example.com/page1", "https://example.com/page2"],
            mode="markdown",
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
                "type": "extraction",
                "totalUrls": 2,
                "processedUrls": 2,
                "failedUrls": 0,
                "config": {"mode": "markdown"},
                "createdAt": "2024-01-15T10:00:00Z",
                "completedAt": "2024-01-15T10:01:00Z",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        job = extraction.get_batch_job(GetBatchJobRequest(id="batch_123"))

        assert job.id == "batch_123"
        assert job.status == "completed"
        assert job.processed_urls == 2

    def test_list_batch_jobs(self) -> None:
        """Test listing batch jobs"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/batch?type=extraction": {
                "items": [
                    {
                        "id": "batch_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "status": "completed",
                        "type": "extraction",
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
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.list_batch_jobs()

        assert len(response.items) == 1
        assert response.items[0].status == "completed"

    def test_cancel_batch_job(self) -> None:
        """Test cancelling a batch job"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/batch/batch_123/cancel": {"success": True}
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.cancel_batch_job(GetBatchJobRequest(id="batch_123"))

        assert result["success"] is True


class TestExtractionSchedules:
    """Tests for extraction schedule operations"""

    def test_create_schedule(self) -> None:
        """Test creating a schedule"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/schedules": {
                "id": "schedule_123",
                "status": "active",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.create_schedule(CreateExtractionScheduleRequest(
            url="https://example.com/page",
            frequency="daily",
            mode="markdown",
        ))

        assert response.id == "schedule_123"

    def test_get_schedule(self) -> None:
        """Test getting a schedule"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/schedules/schedule_123": {
                "id": "schedule_123",
                "organizationId": "org_1",
                "environment": "production",
                "type": "extraction",
                "isActive": True,
                "frequency": "daily",
                "config": {
                    "url": "https://example.com/page",
                    "mode": "markdown",
                },
                "lastRunAt": None,
                "nextRunAt": "2024-01-16T10:00:00Z",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        schedule = extraction.get_schedule(GetScheduleRequest(id="schedule_123"))

        assert schedule.id == "schedule_123"
        assert schedule.is_active is True

    def test_list_schedules(self) -> None:
        """Test listing schedules"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/schedules?type=extraction&isActive=true": {
                "items": [
                    {
                        "id": "schedule_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "type": "extraction",
                        "isActive": True,
                        "frequency": "daily",
                        "config": {},
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.list_schedules(ListSchedulesRequest(is_active=True))

        assert len(response.items) == 1

    def test_update_schedule(self) -> None:
        """Test updating a schedule"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/schedules/schedule_123": {"success": True}
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.update_schedule(UpdateExtractionScheduleRequest(
            id="schedule_123",
            frequency="weekly",
        ))

        assert result["success"] is True

    def test_delete_schedule(self) -> None:
        """Test deleting a schedule"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/webdata/schedules/schedule_123": {"success": True}
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.delete_schedule(GetScheduleRequest(id="schedule_123"))

        assert result["success"] is True

    def test_toggle_schedule(self) -> None:
        """Test toggling a schedule"""
        mock_http = MockHTTPClient(responses={
            "POST:/webdata/schedules/schedule_123/toggle": {"success": True}
        })
        extraction = Extraction(mock_http)  # type: ignore

        result = extraction.toggle_schedule(GetScheduleRequest(id="schedule_123"))

        assert result["success"] is True


class TestExtractionUsage:
    """Tests for extraction usage operations"""

    def test_get_usage(self) -> None:
        """Test getting usage stats"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/usage": {
                "totalExtractions": 100,
                "successfulExtractions": 95,
                "failedExtractions": 5,
                "totalTokens": 50000,
                "estimatedCost": 0.50,
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        usage = extraction.get_usage()

        assert usage.total_extractions == 100
        assert usage.successful_extractions == 95

    def test_get_usage_with_filters(self) -> None:
        """Test getting usage with date filters"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/usage?environment=production&periodStart=2024-01-01&periodEnd=2024-01-31": {
                "totalExtractions": 50,
                "successfulExtractions": 48,
                "failedExtractions": 2,
                "totalTokens": 25000,
                "estimatedCost": 0.25,
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        usage = extraction.get_usage(GetUsageRequest(
            environment="production",
            period_start="2024-01-01",
            period_end="2024-01-31",
        ))

        assert usage.total_extractions == 50

    def test_get_usage_daily(self) -> None:
        """Test getting daily usage breakdown"""
        mock_http = MockHTTPClient(responses={
            "GET:/webdata/usage/daily": {
                "items": [
                    {
                        "date": "2024-01-15",
                        "extractions": 10,
                        "tokens": 5000,
                    },
                    {
                        "date": "2024-01-16",
                        "extractions": 15,
                        "tokens": 7500,
                    },
                ],
            }
        })
        extraction = Extraction(mock_http)  # type: ignore

        response = extraction.get_usage_daily()

        assert len(response.items) == 2


class TestAsyncExtraction:
    """Tests for async Extraction client"""

    @pytest.mark.asyncio
    async def test_extract(self) -> None:
        """Test extracting content asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/webdata/extractions": {
                "id": "ext_async_123",
                "status": "pending",
            }
        })
        extraction = AsyncExtraction(mock_http)  # type: ignore

        response = await extraction.extract(CreateExtractionRequest(
            url="https://example.com/article",
            mode="auto",
        ))

        assert response.id == "ext_async_123"
        assert response.status == "pending"

    @pytest.mark.asyncio
    async def test_get_extraction(self) -> None:
        """Test getting an extraction asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/webdata/extractions/ext_async_123": {
                "id": "ext_async_123",
                "organizationId": "org_1",
                "environment": "production",
                "url": "https://example.com/article",
                "mode": "markdown",
                "status": "completed",
                "markdown": "# Test Content",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        extraction = AsyncExtraction(mock_http)  # type: ignore

        result = await extraction.get(GetExtractionRequest(id="ext_async_123"))

        assert result.id == "ext_async_123"
        assert result.status == "completed"
        assert result.markdown == "# Test Content"

    @pytest.mark.asyncio
    async def test_list_extractions(self) -> None:
        """Test listing extractions asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/webdata/extractions": {
                "items": [
                    {
                        "id": "ext_1",
                        "organizationId": "org_1",
                        "environment": "production",
                        "url": "https://example.com/page",
                        "mode": "markdown",
                        "status": "completed",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "nextCursor": None,
            }
        })
        extraction = AsyncExtraction(mock_http)  # type: ignore

        response = await extraction.list()

        assert len(response.items) == 1

    @pytest.mark.asyncio
    async def test_batch(self) -> None:
        """Test creating a batch job asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/webdata/batch/extractions": {
                "id": "batch_async_123",
                "status": "pending",
                "totalUrls": 3,
            }
        })
        extraction = AsyncExtraction(mock_http)  # type: ignore

        response = await extraction.batch(CreateBatchExtractionsRequest(
            urls=["https://example.com/p1", "https://example.com/p2"],
            mode="markdown",
        ))

        assert response.id == "batch_async_123"

    @pytest.mark.asyncio
    async def test_extract_and_wait(self) -> None:
        """Test async extract_and_wait"""
        call_count = [0]

        async def mock_get(path: str):
            if "/webdata/extractions/ext_123" in path:
                call_count[0] += 1
                return {
                    "id": "ext_123",
                    "organizationId": "org_1",
                    "environment": "production",
                    "url": "https://example.com/article",
                    "mode": "markdown",
                    "status": "completed",
                    "markdown": "# Extracted",
                    "createdAt": "2024-01-15T10:00:00Z",
                }
            return {"success": True}

        async def mock_post(path: str, body=None):
            if "/webdata/extractions" in path:
                return {"id": "ext_123", "status": "pending"}
            return {"success": True}

        mock_http = MockAsyncHTTPClient()
        mock_http.get = mock_get  # type: ignore
        mock_http.post = mock_post  # type: ignore
        extraction = AsyncExtraction(mock_http)  # type: ignore

        result = await extraction.extract_and_wait(
            CreateExtractionRequest(url="https://example.com/article", mode="markdown"),
            poll_interval=0.01,
            timeout=1.0,
        )

        assert result.status == "completed"
        assert call_count[0] >= 1
