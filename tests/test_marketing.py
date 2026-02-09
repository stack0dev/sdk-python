"""
Tests for the Marketing module
"""

from __future__ import annotations

from datetime import datetime

import pytest

from stack0.marketing import AsyncMarketing, Marketing
from stack0.marketing.types import (
    AnalyticsOverviewRequest,
    ApproveContentRequest,
    ContentPerformanceRequest,
    CreateAssetJobRequest,
    CreateContentRequest,
    CreateScriptRequest,
    CreateScriptVersionRequest,
    DiscoverTrendsRequest,
    DismissOpportunityRequest,
    GenerateOpportunitiesRequest,
    GetCurrentUsageRequest,
    GetSettingsRequest,
    GetTotalUsageRequest,
    GetUsageHistoryRequest,
    ListAssetJobsRequest,
    ListCalendarEntriesRequest,
    ListContentRequest,
    ListOpportunitiesRequest,
    ListScriptsRequest,
    ListTrendsRequest,
    MarkPublishedRequest,
    OpportunityConversionRequest,
    RejectContentRequest,
    ScheduleContentRequest,
    TrendAnalyticsRequest,
    UpdateAssetJobStatusRequest,
    UpdateCalendarEntryRequest,
    UpdateContentRequest,
    UpdateScriptRequest,
    UpdateSettingsRequest,
    UpdateTrendStatusRequest,
)
from tests.conftest import MockAsyncHTTPClient, MockHTTPClient


class TestTrends:
    """Tests for trend operations"""

    def test_discover_trends(self) -> None:
        """Test discovering trends"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/trends/discover": {
                "trendsDiscovered": 5,
                "trends": [
                    {
                        "id": "trend_1",
                        "title": "AI in Marketing",
                        "source": "twitter",
                        "status": "active",
                        "score": 85.0,
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        response = marketing.discover_trends(DiscoverTrendsRequest(
            project_slug="my-project",
            environment="production",
            sources=["twitter", "reddit"],
        ))

        assert response.trends_discovered == 5
        assert len(response.trends) == 1
        assert response.trends[0].title == "AI in Marketing"

    def test_list_trends(self) -> None:
        """Test listing trends"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/trends?projectSlug=my-project&environment=production&status=active": [
                {
                    "id": "trend_1",
                    "title": "AI in Marketing",
                    "source": "twitter",
                    "status": "active",
                    "score": 85.0,
                    "createdAt": "2024-01-15T10:00:00Z",
                },
                {
                    "id": "trend_2",
                    "title": "No-Code Tools",
                    "source": "reddit",
                    "status": "active",
                    "score": 75.0,
                    "createdAt": "2024-01-15T11:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        trends = marketing.list_trends(ListTrendsRequest(
            project_slug="my-project",
            environment="production",
            status="active",
        ))

        assert len(trends) == 2
        assert trends[0].title == "AI in Marketing"

    def test_get_trend(self) -> None:
        """Test getting a trend by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/trends/trend_123": {
                "id": "trend_123",
                "title": "AI in Marketing",
                "source": "twitter",
                "status": "active",
                "score": 85.0,
                "keywords": ["AI", "marketing", "automation"],
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        trend = marketing.get_trend("trend_123")

        assert trend.id == "trend_123"
        assert trend.title == "AI in Marketing"

    def test_update_trend_status(self) -> None:
        """Test updating trend status"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/marketing/trends/trend_123/status": {
                "success": True,
                "status": "dismissed",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        response = marketing.update_trend_status(UpdateTrendStatusRequest(
            trend_id="trend_123",
            status="dismissed",
        ))

        assert response.success is True
        assert response.status == "dismissed"


class TestOpportunities:
    """Tests for opportunity operations"""

    def test_generate_opportunities(self) -> None:
        """Test generating opportunities"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/opportunities/generate": {
                "opportunitiesGenerated": 3,
                "opportunities": [
                    {
                        "id": "opp_1",
                        "title": "Blog post about AI trends",
                        "contentType": "blog",
                        "priority": "high",
                        "status": "pending",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        response = marketing.generate_opportunities(GenerateOpportunitiesRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert response.opportunities_generated == 3
        assert len(response.opportunities) == 1

    def test_list_opportunities(self) -> None:
        """Test listing opportunities"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/opportunities?projectSlug=my-project&environment=production": [
                {
                    "id": "opp_1",
                    "title": "Blog post about AI trends",
                    "contentType": "blog",
                    "priority": "high",
                    "status": "pending",
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        opportunities = marketing.list_opportunities(ListOpportunitiesRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert len(opportunities) == 1
        assert opportunities[0].title == "Blog post about AI trends"

    def test_get_opportunity(self) -> None:
        """Test getting an opportunity"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/opportunities/opp_123": {
                "id": "opp_123",
                "title": "Blog post about AI trends",
                "contentType": "blog",
                "priority": "high",
                "status": "pending",
                "description": "Write an article about AI trends in 2024",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        opportunity = marketing.get_opportunity("opp_123")

        assert opportunity.id == "opp_123"
        assert opportunity.content_type == "blog"

    def test_dismiss_opportunity(self) -> None:
        """Test dismissing an opportunity"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/opportunities/opp_123/dismiss": {
                "success": True,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        result = marketing.dismiss_opportunity(DismissOpportunityRequest(
            opportunity_id="opp_123",
        ))

        assert result["success"] is True


class TestContent:
    """Tests for content operations"""

    def test_create_content(self) -> None:
        """Test creating content"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/content": {
                "id": "content_123",
                "title": "10 AI Marketing Trends",
                "contentType": "blog",
                "status": "draft",
                "approvalStatus": "pending",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        content = marketing.create_content(CreateContentRequest(
            project_slug="my-project",
            environment="production",
            title="10 AI Marketing Trends",
            content_type="blog",
            body="# 10 AI Marketing Trends\n\nContent here...",
        ))

        assert content.id == "content_123"
        assert content.status == "draft"

    def test_list_content(self) -> None:
        """Test listing content"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/content?projectSlug=my-project&environment=production&status=published": [
                {
                    "id": "content_1",
                    "title": "Published Article",
                    "contentType": "blog",
                    "status": "published",
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        content_list = marketing.list_content(ListContentRequest(
            project_slug="my-project",
            environment="production",
            status="published",
        ))

        assert len(content_list) == 1
        assert content_list[0].status == "published"

    def test_get_content(self) -> None:
        """Test getting content by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/content/content_123": {
                "id": "content_123",
                "title": "10 AI Marketing Trends",
                "contentType": "blog",
                "status": "draft",
                "body": "# 10 AI Marketing Trends\n\nContent here...",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        content = marketing.get_content("content_123")

        assert content.id == "content_123"
        assert content.title == "10 AI Marketing Trends"

    def test_update_content(self) -> None:
        """Test updating content"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/marketing/content/content_123": {
                "id": "content_123",
                "title": "Updated Title",
                "contentType": "blog",
                "status": "draft",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        content = marketing.update_content(UpdateContentRequest(
            content_id="content_123",
            title="Updated Title",
        ))

        assert content.title == "Updated Title"

    def test_approve_content(self) -> None:
        """Test approving content"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/content/content_123/approve": {
                "id": "content_123",
                "title": "Approved Article",
                "contentType": "blog",
                "status": "draft",
                "approvalStatus": "approved",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        content = marketing.approve_content(ApproveContentRequest(
            content_id="content_123",
        ))

        assert content.approval_status == "approved"

    def test_reject_content(self) -> None:
        """Test rejecting content"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/content/content_123/reject": {
                "id": "content_123",
                "title": "Rejected Article",
                "contentType": "blog",
                "status": "draft",
                "approvalStatus": "rejected",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        content = marketing.reject_content(RejectContentRequest(
            content_id="content_123",
            reason="Needs more research",
        ))

        assert content.approval_status == "rejected"

    def test_delete_content(self) -> None:
        """Test deleting content"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/marketing/content/content_123": {
                "success": True,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        result = marketing.delete_content("content_123")

        assert result["success"] is True


class TestScripts:
    """Tests for script operations"""

    def test_create_script(self) -> None:
        """Test creating a script"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/scripts": {
                "id": "script_123",
                "contentId": "content_123",
                "version": 1,
                "body": "Script content here...",
                "status": "draft",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        script = marketing.create_script(CreateScriptRequest(
            project_slug="my-project",
            environment="production",
            content_id="content_123",
            body="Script content here...",
        ))

        assert script.id == "script_123"
        assert script.version == 1

    def test_list_scripts(self) -> None:
        """Test listing scripts"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/scripts?projectSlug=my-project&environment=production": [
                {
                    "id": "script_1",
                    "contentId": "content_1",
                    "version": 1,
                    "status": "approved",
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        scripts = marketing.list_scripts(ListScriptsRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert len(scripts) == 1

    def test_get_script(self) -> None:
        """Test getting a script"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/scripts/script_123": {
                "id": "script_123",
                "contentId": "content_123",
                "version": 1,
                "body": "Script content here...",
                "status": "draft",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        script = marketing.get_script("script_123")

        assert script.id == "script_123"

    def test_update_script(self) -> None:
        """Test updating a script"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/marketing/scripts/script_123": {
                "id": "script_123",
                "contentId": "content_123",
                "version": 1,
                "body": "Updated script content",
                "status": "draft",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        script = marketing.update_script(UpdateScriptRequest(
            script_id="script_123",
            body="Updated script content",
        ))

        assert script.body == "Updated script content"

    def test_create_script_version(self) -> None:
        """Test creating a new script version"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/scripts/script_123/versions": {
                "id": "script_124",
                "contentId": "content_123",
                "version": 2,
                "body": "Version 2 content",
                "status": "draft",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        script = marketing.create_script_version(CreateScriptVersionRequest(
            script_id="script_123",
            body="Version 2 content",
        ))

        assert script.version == 2

    def test_get_script_versions(self) -> None:
        """Test getting script versions"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/scripts/script_123/versions": [
                {
                    "id": "script_123",
                    "contentId": "content_123",
                    "version": 1,
                    "status": "draft",
                    "createdAt": "2024-01-15T10:00:00Z",
                },
                {
                    "id": "script_124",
                    "contentId": "content_123",
                    "version": 2,
                    "status": "approved",
                    "createdAt": "2024-01-15T11:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        versions = marketing.get_script_versions("script_123")

        assert len(versions) == 2

    def test_delete_script(self) -> None:
        """Test deleting a script"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/marketing/scripts/script_123": {
                "success": True,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        result = marketing.delete_script("script_123")

        assert result.success is True


class TestAnalytics:
    """Tests for analytics operations"""

    def test_get_analytics_overview(self) -> None:
        """Test getting analytics overview"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/analytics/overview?projectSlug=my-project&environment=production": {
                "totalContent": 50,
                "publishedContent": 40,
                "totalViews": 10000,
                "totalEngagements": 500,
                "averageEngagementRate": 5.0,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        overview = marketing.get_analytics_overview(AnalyticsOverviewRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert overview.total_content == 50
        assert overview.published_content == 40

    def test_get_content_performance(self) -> None:
        """Test getting content performance"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/analytics/performance?projectSlug=my-project&environment=production": [
                {
                    "contentId": "content_1",
                    "title": "Top Article",
                    "views": 5000,
                    "engagements": 250,
                    "engagementRate": 5.0,
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        performance = marketing.get_content_performance(ContentPerformanceRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert len(performance) == 1
        assert performance[0].views == 5000

    def test_get_trend_analytics(self) -> None:
        """Test getting trend analytics"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/analytics/trends?projectSlug=my-project": {
                "totalTrends": 100,
                "activeTrends": 20,
                "dismissedTrends": 50,
                "convertedTrends": 30,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        analytics = marketing.get_trend_analytics(TrendAnalyticsRequest(
            project_slug="my-project",
        ))

        assert analytics.total_trends == 100
        assert analytics.active_trends == 20

    def test_get_opportunity_conversion(self) -> None:
        """Test getting opportunity conversion analytics"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/analytics/conversion?projectSlug=my-project": {
                "totalOpportunities": 50,
                "convertedOpportunities": 25,
                "conversionRate": 50.0,
                "averageTimeToConvert": 48.0,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        conversion = marketing.get_opportunity_conversion(OpportunityConversionRequest(
            project_slug="my-project",
        ))

        assert conversion.conversion_rate == 50.0


class TestCalendar:
    """Tests for calendar operations"""

    def test_schedule_content(self) -> None:
        """Test scheduling content"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/calendar/schedule": {
                "id": "entry_123",
                "contentId": "content_123",
                "scheduledFor": "2024-01-20T10:00:00Z",
                "status": "scheduled",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        entry = marketing.schedule_content(ScheduleContentRequest(
            project_slug="my-project",
            environment="production",
            content_id="content_123",
            scheduled_for=datetime(2024, 1, 20, 10, 0, 0),
        ))

        assert entry.id == "entry_123"
        assert entry.status == "scheduled"

    def test_list_calendar_entries(self) -> None:
        """Test listing calendar entries"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/calendar?projectSlug=my-project": [
                {
                    "id": "entry_1",
                    "contentId": "content_1",
                    "scheduledFor": "2024-01-20T10:00:00Z",
                    "status": "scheduled",
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        entries = marketing.list_calendar_entries(ListCalendarEntriesRequest(
            project_slug="my-project",
        ))

        assert len(entries) == 1

    def test_get_calendar_entry(self) -> None:
        """Test getting a calendar entry"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/calendar/entry_123": {
                "id": "entry_123",
                "contentId": "content_123",
                "scheduledFor": "2024-01-20T10:00:00Z",
                "status": "scheduled",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        entry = marketing.get_calendar_entry("entry_123")

        assert entry.id == "entry_123"

    def test_update_calendar_entry(self) -> None:
        """Test updating a calendar entry"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/marketing/calendar/entry_123": {
                "id": "entry_123",
                "contentId": "content_123",
                "scheduledFor": "2024-01-21T10:00:00Z",
                "status": "scheduled",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        entry = marketing.update_calendar_entry(UpdateCalendarEntryRequest(
            entry_id="entry_123",
            scheduled_for=datetime(2024, 1, 21, 10, 0, 0),
        ))

        assert entry.id == "entry_123"

    def test_cancel_calendar_entry(self) -> None:
        """Test cancelling a calendar entry"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/calendar/entry_123/cancel": {
                "success": True,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        result = marketing.cancel_calendar_entry("entry_123")

        assert result.success is True

    def test_mark_content_published(self) -> None:
        """Test marking content as published"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/calendar/entry_123/published": {
                "id": "entry_123",
                "contentId": "content_123",
                "scheduledFor": "2024-01-20T10:00:00Z",
                "status": "published",
                "publishedAt": "2024-01-20T10:00:00Z",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        entry = marketing.mark_content_published(MarkPublishedRequest(
            entry_id="entry_123",
        ))

        assert entry.status == "published"


class TestAssetJobs:
    """Tests for asset job operations"""

    def test_create_asset_job(self) -> None:
        """Test creating an asset job"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/assets/jobs": {
                "id": "job_123",
                "contentId": "content_123",
                "jobType": "thumbnail",
                "status": "pending",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        job = marketing.create_asset_job(CreateAssetJobRequest(
            project_slug="my-project",
            content_id="content_123",
            job_type="thumbnail",
        ))

        assert job.id == "job_123"
        assert job.status == "pending"

    def test_list_asset_jobs(self) -> None:
        """Test listing asset jobs"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/assets/jobs?projectSlug=my-project": [
                {
                    "id": "job_1",
                    "contentId": "content_1",
                    "jobType": "thumbnail",
                    "status": "completed",
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        jobs = marketing.list_asset_jobs(ListAssetJobsRequest(
            project_slug="my-project",
        ))

        assert len(jobs) == 1

    def test_get_asset_job(self) -> None:
        """Test getting an asset job"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/assets/jobs/job_123": {
                "id": "job_123",
                "contentId": "content_123",
                "jobType": "thumbnail",
                "status": "completed",
                "outputUrl": "https://cdn.stack0.dev/thumbnail.png",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        job = marketing.get_asset_job("job_123")

        assert job.id == "job_123"
        assert job.status == "completed"

    def test_update_asset_job_status(self) -> None:
        """Test updating asset job status"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/marketing/assets/jobs/job_123/status": {
                "id": "job_123",
                "contentId": "content_123",
                "jobType": "thumbnail",
                "status": "completed",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        job = marketing.update_asset_job_status(UpdateAssetJobStatusRequest(
            job_id="job_123",
            status="completed",
        ))

        assert job.status == "completed"

    def test_retry_asset_job(self) -> None:
        """Test retrying an asset job"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/assets/jobs/job_123/retry": {
                "id": "job_123",
                "contentId": "content_123",
                "jobType": "thumbnail",
                "status": "pending",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        job = marketing.retry_asset_job("job_123")

        assert job.status == "pending"

    def test_cancel_asset_job(self) -> None:
        """Test cancelling an asset job"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/assets/jobs/job_123/cancel": {
                "id": "job_123",
                "contentId": "content_123",
                "jobType": "thumbnail",
                "status": "cancelled",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        job = marketing.cancel_asset_job("job_123")

        assert job.status == "cancelled"


class TestSettings:
    """Tests for settings operations"""

    def test_get_settings(self) -> None:
        """Test getting marketing settings"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/settings?projectSlug=my-project": {
                "projectSlug": "my-project",
                "environment": "production",
                "trendSources": ["twitter", "reddit"],
                "autoGenerateOpportunities": True,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        settings = marketing.get_settings(GetSettingsRequest(
            project_slug="my-project",
        ))

        assert settings.project_slug == "my-project"
        assert settings.auto_generate_opportunities is True

    def test_update_settings(self) -> None:
        """Test updating marketing settings"""
        mock_http = MockHTTPClient(responses={
            "POST:/marketing/settings": {
                "success": True,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        result = marketing.update_settings(UpdateSettingsRequest(
            project_slug="my-project",
            environment="production",
            auto_generate_opportunities=False,
        ))

        assert result.success is True


class TestUsage:
    """Tests for usage operations"""

    def test_get_current_usage(self) -> None:
        """Test getting current usage"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/usage/current?projectSlug=my-project": {
                "periodStart": "2024-01-01T00:00:00Z",
                "periodEnd": "2024-01-31T23:59:59Z",
                "trendsDiscovered": 100,
                "opportunitiesGenerated": 50,
                "contentCreated": 30,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        usage = marketing.get_current_usage(GetCurrentUsageRequest(
            project_slug="my-project",
        ))

        assert usage.trends_discovered == 100

    def test_get_usage_history(self) -> None:
        """Test getting usage history"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/usage/history?projectSlug=my-project": [
                {
                    "periodStart": "2024-01-01T00:00:00Z",
                    "periodEnd": "2024-01-31T23:59:59Z",
                    "trendsDiscovered": 100,
                    "opportunitiesGenerated": 50,
                },
            ]
        })
        marketing = Marketing(mock_http)  # type: ignore

        history = marketing.get_usage_history(GetUsageHistoryRequest(
            project_slug="my-project",
        ))

        assert len(history) == 1

    def test_get_total_usage(self) -> None:
        """Test getting total usage"""
        mock_http = MockHTTPClient(responses={
            "GET:/marketing/usage/total?projectSlug=my-project": {
                "trendsDiscovered": 500,
                "opportunitiesGenerated": 200,
                "contentCreated": 100,
            }
        })
        marketing = Marketing(mock_http)  # type: ignore

        total = marketing.get_total_usage(GetTotalUsageRequest(
            project_slug="my-project",
        ))

        assert total.trends_discovered == 500


class TestAsyncMarketing:
    """Tests for async Marketing client"""

    @pytest.mark.asyncio
    async def test_discover_trends(self) -> None:
        """Test async discover trends"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/marketing/trends/discover": {
                "trendsDiscovered": 3,
                "trends": [],
            }
        })
        marketing = AsyncMarketing(mock_http)  # type: ignore

        response = await marketing.discover_trends(DiscoverTrendsRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert response.trends_discovered == 3

    @pytest.mark.asyncio
    async def test_list_trends(self) -> None:
        """Test async list trends"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/marketing/trends?projectSlug=my-project&environment=production": [
                {
                    "id": "trend_1",
                    "title": "AI Trends",
                    "source": "twitter",
                    "status": "active",
                    "score": 85.0,
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            ]
        })
        marketing = AsyncMarketing(mock_http)  # type: ignore

        trends = await marketing.list_trends(ListTrendsRequest(
            project_slug="my-project",
            environment="production",
        ))

        assert len(trends) == 1

    @pytest.mark.asyncio
    async def test_create_content(self) -> None:
        """Test async create content"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/marketing/content": {
                "id": "content_123",
                "title": "New Article",
                "contentType": "blog",
                "status": "draft",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = AsyncMarketing(mock_http)  # type: ignore

        content = await marketing.create_content(CreateContentRequest(
            project_slug="my-project",
            environment="production",
            title="New Article",
            content_type="blog",
            body="Content here...",
        ))

        assert content.id == "content_123"

    @pytest.mark.asyncio
    async def test_schedule_content(self) -> None:
        """Test async schedule content"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/marketing/calendar/schedule": {
                "id": "entry_123",
                "contentId": "content_123",
                "scheduledFor": "2024-01-20T10:00:00Z",
                "status": "scheduled",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        marketing = AsyncMarketing(mock_http)  # type: ignore

        entry = await marketing.schedule_content(ScheduleContentRequest(
            project_slug="my-project",
            environment="production",
            content_id="content_123",
            scheduled_for=datetime(2024, 1, 20, 10, 0, 0),
        ))

        assert entry.status == "scheduled"
