"""
Stack0 Marketing Client
Discover trends, generate content opportunities, and manage marketing content
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .types import (
    AnalyticsOverviewRequest,
    AnalyticsOverviewResponse,
    ApproveContentRequest,
    AssetJob,
    CalendarEntry,
    CancelCalendarEntryResponse,
    Content,
    ContentPerformanceItem,
    ContentPerformanceRequest,
    CreateAssetJobRequest,
    CreateContentRequest,
    CreateScriptRequest,
    CreateScriptVersionRequest,
    CurrentUsageResponse,
    DeleteScriptResponse,
    DiscoverTrendsRequest,
    DiscoverTrendsResponse,
    DismissOpportunityRequest,
    GenerateOpportunitiesRequest,
    GenerateOpportunitiesResponse,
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
    MarketingSettings,
    MarketingUsage,
    Opportunity,
    OpportunityConversionRequest,
    OpportunityConversionResponse,
    RecordUsageRequest,
    RejectContentRequest,
    ScheduleContentRequest,
    Script,
    TotalUsageResponse,
    Trend,
    TrendAnalyticsRequest,
    TrendAnalyticsResponse,
    UpdateAssetJobStatusRequest,
    UpdateCalendarEntryRequest,
    UpdateContentRequest,
    UpdateScriptRequest,
    UpdateSettingsRequest,
    UpdateSettingsResponse,
    UpdateTrendStatusRequest,
    UpdateTrendStatusResponse,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Marketing:
    """Stack0 Marketing SDK Client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    # Trends
    def discover_trends(self, request: DiscoverTrendsRequest) -> DiscoverTrendsResponse:
        """Discover new trends from all sources"""
        data = self._http.post("/marketing/trends/discover", request.model_dump(by_alias=True, exclude_none=True))
        return DiscoverTrendsResponse.model_validate(data)

    def list_trends(self, request: ListTrendsRequest) -> list[Trend]:
        """List trends for a project"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.status:
            params.append(f"status={request.status}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/trends?{query}")
        return [Trend.model_validate(t) for t in data]

    def get_trend(self, trend_id: str) -> Trend:
        """Get a single trend by ID"""
        data = self._http.get(f"/marketing/trends/{trend_id}")
        return Trend.model_validate(data)

    def update_trend_status(self, request: UpdateTrendStatusRequest) -> UpdateTrendStatusResponse:
        """Update trend status"""
        data = self._http.patch(f"/marketing/trends/{request.trend_id}/status", {"status": request.status})
        return UpdateTrendStatusResponse.model_validate(data)

    # Opportunities
    def generate_opportunities(self, request: GenerateOpportunitiesRequest) -> GenerateOpportunitiesResponse:
        """Generate content opportunities from active trends"""
        data = self._http.post("/marketing/opportunities/generate", request.model_dump(by_alias=True, exclude_none=True))
        return GenerateOpportunitiesResponse.model_validate(data)

    def list_opportunities(self, request: ListOpportunitiesRequest) -> list[Opportunity]:
        """List opportunities for a project"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.status:
            params.append(f"status={request.status}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/opportunities?{query}")
        return [Opportunity.model_validate(o) for o in data]

    def get_opportunity(self, opportunity_id: str) -> Opportunity:
        """Get a single opportunity by ID"""
        data = self._http.get(f"/marketing/opportunities/{opportunity_id}")
        return Opportunity.model_validate(data)

    def dismiss_opportunity(self, request: DismissOpportunityRequest) -> dict[str, bool]:
        """Dismiss an opportunity"""
        return self._http.post(f"/marketing/opportunities/{request.opportunity_id}/dismiss", {})

    # Content
    def create_content(self, request: CreateContentRequest) -> Content:
        """Create new marketing content"""
        data = self._http.post("/marketing/content", request.model_dump(by_alias=True, exclude_none=True))
        return Content.model_validate(data)

    def list_content(self, request: ListContentRequest) -> list[Content]:
        """List content with filters"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.status:
            params.append(f"status={request.status}")
        if request.content_type:
            params.append(f"contentType={request.content_type}")
        if request.approval_status:
            params.append(f"approvalStatus={request.approval_status}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/content?{query}")
        return [Content.model_validate(c) for c in data]

    def get_content(self, content_id: str) -> Content:
        """Get a single content by ID"""
        data = self._http.get(f"/marketing/content/{content_id}")
        return Content.model_validate(data)

    def update_content(self, request: UpdateContentRequest) -> Content:
        """Update content"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"content_id"})
        data = self._http.patch(f"/marketing/content/{request.content_id}", body)
        return Content.model_validate(data)

    def approve_content(self, request: ApproveContentRequest) -> Content:
        """Approve content for publishing"""
        data = self._http.post(
            f"/marketing/content/{request.content_id}/approve",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return Content.model_validate(data)

    def reject_content(self, request: RejectContentRequest) -> Content:
        """Reject content"""
        data = self._http.post(
            f"/marketing/content/{request.content_id}/reject",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return Content.model_validate(data)

    def delete_content(self, content_id: str) -> dict[str, bool]:
        """Delete content"""
        return self._http.delete_with_body(f"/marketing/content/{content_id}", {"contentId": content_id})

    # Scripts
    def create_script(self, request: CreateScriptRequest) -> Script:
        """Create a new script"""
        data = self._http.post("/marketing/scripts", request.model_dump(by_alias=True, exclude_none=True))
        return Script.model_validate(data)

    def list_scripts(self, request: ListScriptsRequest) -> list[Script]:
        """List scripts"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.content_id:
            params.append(f"contentId={request.content_id}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/scripts?{query}")
        return [Script.model_validate(s) for s in data]

    def get_script(self, script_id: str) -> Script:
        """Get a single script by ID"""
        data = self._http.get(f"/marketing/scripts/{script_id}")
        return Script.model_validate(data)

    def update_script(self, request: UpdateScriptRequest) -> Script:
        """Update a script"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"script_id"})
        data = self._http.patch(f"/marketing/scripts/{request.script_id}", body)
        return Script.model_validate(data)

    def create_script_version(self, request: CreateScriptVersionRequest) -> Script:
        """Create a new version of a script"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"script_id"})
        data = self._http.post(f"/marketing/scripts/{request.script_id}/versions", body)
        return Script.model_validate(data)

    def get_script_versions(self, script_id: str) -> list[Script]:
        """Get all versions of a script"""
        data = self._http.get(f"/marketing/scripts/{script_id}/versions")
        return [Script.model_validate(s) for s in data]

    def delete_script(self, script_id: str) -> DeleteScriptResponse:
        """Delete a script"""
        data = self._http.delete(f"/marketing/scripts/{script_id}")
        return DeleteScriptResponse.model_validate(data)

    # Analytics
    def get_analytics_overview(self, request: AnalyticsOverviewRequest) -> AnalyticsOverviewResponse:
        """Get analytics overview"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/analytics/overview?{query}")
        return AnalyticsOverviewResponse.model_validate(data)

    def get_content_performance(self, request: ContentPerformanceRequest) -> list[ContentPerformanceItem]:
        """Get content performance metrics"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.content_type:
            params.append(f"contentType={request.content_type}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/analytics/performance?{query}")
        return [ContentPerformanceItem.model_validate(c) for c in data]

    def get_trend_analytics(self, request: TrendAnalyticsRequest) -> TrendAnalyticsResponse:
        """Get trend discovery analytics"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/analytics/trends?{query}")
        return TrendAnalyticsResponse.model_validate(data)

    def get_opportunity_conversion(self, request: OpportunityConversionRequest) -> OpportunityConversionResponse:
        """Get opportunity conversion analytics"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/analytics/conversion?{query}")
        return OpportunityConversionResponse.model_validate(data)

    # Calendar
    def schedule_content(self, request: ScheduleContentRequest) -> CalendarEntry:
        """Schedule content for publishing"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        body["scheduledFor"] = request.scheduled_for.isoformat()
        data = self._http.post("/marketing/calendar/schedule", body)
        return CalendarEntry.model_validate(data)

    def list_calendar_entries(self, request: ListCalendarEntriesRequest) -> list[CalendarEntry]:
        """List scheduled content"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/calendar?{query}")
        return [CalendarEntry.model_validate(e) for e in data]

    def get_calendar_entry(self, entry_id: str) -> CalendarEntry:
        """Get a single calendar entry by ID"""
        data = self._http.get(f"/marketing/calendar/{entry_id}")
        return CalendarEntry.model_validate(data)

    def update_calendar_entry(self, request: UpdateCalendarEntryRequest) -> CalendarEntry:
        """Update a calendar entry"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"entry_id"})
        if request.scheduled_for:
            body["scheduledFor"] = request.scheduled_for.isoformat()
        data = self._http.patch(f"/marketing/calendar/{request.entry_id}", body)
        return CalendarEntry.model_validate(data)

    def cancel_calendar_entry(self, entry_id: str) -> CancelCalendarEntryResponse:
        """Cancel a scheduled calendar entry"""
        data = self._http.post(f"/marketing/calendar/{entry_id}/cancel", {})
        return CancelCalendarEntryResponse.model_validate(data)

    def mark_content_published(self, request: MarkPublishedRequest) -> CalendarEntry:
        """Mark content as published"""
        body = {}
        if request.published_at:
            body["publishedAt"] = request.published_at.isoformat()
        data = self._http.post(f"/marketing/calendar/{request.entry_id}/published", body)
        return CalendarEntry.model_validate(data)

    # Assets
    def create_asset_job(self, request: CreateAssetJobRequest) -> AssetJob:
        """Create an asset generation job"""
        data = self._http.post("/marketing/assets/jobs", request.model_dump(by_alias=True, exclude_none=True))
        return AssetJob.model_validate(data)

    def list_asset_jobs(self, request: ListAssetJobsRequest) -> list[AssetJob]:
        """List asset jobs"""
        params = [f"projectSlug={request.project_slug}"]
        if request.content_id:
            params.append(f"contentId={request.content_id}")
        if request.status:
            params.append(f"status={request.status}")
        if request.job_type:
            params.append(f"jobType={request.job_type}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/assets/jobs?{query}")
        return [AssetJob.model_validate(j) for j in data]

    def get_asset_job(self, job_id: str) -> AssetJob:
        """Get an asset job by ID"""
        data = self._http.get(f"/marketing/assets/jobs/{job_id}")
        return AssetJob.model_validate(data)

    def update_asset_job_status(self, request: UpdateAssetJobStatusRequest) -> AssetJob:
        """Update asset job status"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"job_id"})
        data = self._http.patch(f"/marketing/assets/jobs/{request.job_id}/status", body)
        return AssetJob.model_validate(data)

    def retry_asset_job(self, job_id: str) -> AssetJob:
        """Retry a failed asset job"""
        data = self._http.post(f"/marketing/assets/jobs/{job_id}/retry", {})
        return AssetJob.model_validate(data)

    def cancel_asset_job(self, job_id: str) -> AssetJob:
        """Cancel an asset job"""
        data = self._http.post(f"/marketing/assets/jobs/{job_id}/cancel", {})
        return AssetJob.model_validate(data)

    # Settings
    def get_settings(self, request: GetSettingsRequest) -> MarketingSettings:
        """Get marketing settings for a project"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/settings?{query}")
        return MarketingSettings.model_validate(data)

    def update_settings(self, request: UpdateSettingsRequest) -> UpdateSettingsResponse:
        """Update marketing settings"""
        data = self._http.post("/marketing/settings", request.model_dump(by_alias=True, exclude_none=True))
        return UpdateSettingsResponse.model_validate(data)

    # Usage
    def get_current_usage(self, request: GetCurrentUsageRequest) -> CurrentUsageResponse:
        """Get current period usage"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/usage/current?{query}")
        return CurrentUsageResponse.model_validate(data)

    def get_usage_history(self, request: GetUsageHistoryRequest) -> list[MarketingUsage]:
        """Get usage history"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/usage/history?{query}")
        return [MarketingUsage.model_validate(u) for u in data]

    def get_total_usage(self, request: GetTotalUsageRequest) -> TotalUsageResponse:
        """Get total usage across all periods"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = self._http.get(f"/marketing/usage/total?{query}")
        return TotalUsageResponse.model_validate(data)

    def record_usage(self, request: RecordUsageRequest) -> MarketingUsage:
        """Record usage (typically called internally)"""
        data = self._http.post("/marketing/usage/record", request.model_dump(by_alias=True, exclude_none=True))
        return MarketingUsage.model_validate(data)


class AsyncMarketing:
    """Async Stack0 Marketing SDK Client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    # Trends
    async def discover_trends(self, request: DiscoverTrendsRequest) -> DiscoverTrendsResponse:
        """Discover new trends from all sources"""
        data = await self._http.post("/marketing/trends/discover", request.model_dump(by_alias=True, exclude_none=True))
        return DiscoverTrendsResponse.model_validate(data)

    async def list_trends(self, request: ListTrendsRequest) -> list[Trend]:
        """List trends for a project"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.status:
            params.append(f"status={request.status}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/trends?{query}")
        return [Trend.model_validate(t) for t in data]

    async def get_trend(self, trend_id: str) -> Trend:
        """Get a single trend by ID"""
        data = await self._http.get(f"/marketing/trends/{trend_id}")
        return Trend.model_validate(data)

    async def update_trend_status(self, request: UpdateTrendStatusRequest) -> UpdateTrendStatusResponse:
        """Update trend status"""
        data = await self._http.patch(f"/marketing/trends/{request.trend_id}/status", {"status": request.status})
        return UpdateTrendStatusResponse.model_validate(data)

    # Opportunities
    async def generate_opportunities(self, request: GenerateOpportunitiesRequest) -> GenerateOpportunitiesResponse:
        """Generate content opportunities from active trends"""
        data = await self._http.post(
            "/marketing/opportunities/generate",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return GenerateOpportunitiesResponse.model_validate(data)

    async def list_opportunities(self, request: ListOpportunitiesRequest) -> list[Opportunity]:
        """List opportunities for a project"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.status:
            params.append(f"status={request.status}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/opportunities?{query}")
        return [Opportunity.model_validate(o) for o in data]

    async def get_opportunity(self, opportunity_id: str) -> Opportunity:
        """Get a single opportunity by ID"""
        data = await self._http.get(f"/marketing/opportunities/{opportunity_id}")
        return Opportunity.model_validate(data)

    async def dismiss_opportunity(self, request: DismissOpportunityRequest) -> dict[str, bool]:
        """Dismiss an opportunity"""
        return await self._http.post(f"/marketing/opportunities/{request.opportunity_id}/dismiss", {})

    # Content
    async def create_content(self, request: CreateContentRequest) -> Content:
        """Create new marketing content"""
        data = await self._http.post("/marketing/content", request.model_dump(by_alias=True, exclude_none=True))
        return Content.model_validate(data)

    async def list_content(self, request: ListContentRequest) -> list[Content]:
        """List content with filters"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.status:
            params.append(f"status={request.status}")
        if request.content_type:
            params.append(f"contentType={request.content_type}")
        if request.approval_status:
            params.append(f"approvalStatus={request.approval_status}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/content?{query}")
        return [Content.model_validate(c) for c in data]

    async def get_content(self, content_id: str) -> Content:
        """Get a single content by ID"""
        data = await self._http.get(f"/marketing/content/{content_id}")
        return Content.model_validate(data)

    async def update_content(self, request: UpdateContentRequest) -> Content:
        """Update content"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"content_id"})
        data = await self._http.patch(f"/marketing/content/{request.content_id}", body)
        return Content.model_validate(data)

    async def approve_content(self, request: ApproveContentRequest) -> Content:
        """Approve content for publishing"""
        data = await self._http.post(
            f"/marketing/content/{request.content_id}/approve",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return Content.model_validate(data)

    async def reject_content(self, request: RejectContentRequest) -> Content:
        """Reject content"""
        data = await self._http.post(
            f"/marketing/content/{request.content_id}/reject",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return Content.model_validate(data)

    async def delete_content(self, content_id: str) -> dict[str, bool]:
        """Delete content"""
        return await self._http.delete_with_body(f"/marketing/content/{content_id}", {"contentId": content_id})

    # Scripts
    async def create_script(self, request: CreateScriptRequest) -> Script:
        """Create a new script"""
        data = await self._http.post("/marketing/scripts", request.model_dump(by_alias=True, exclude_none=True))
        return Script.model_validate(data)

    async def list_scripts(self, request: ListScriptsRequest) -> list[Script]:
        """List scripts"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.content_id:
            params.append(f"contentId={request.content_id}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/scripts?{query}")
        return [Script.model_validate(s) for s in data]

    async def get_script(self, script_id: str) -> Script:
        """Get a single script by ID"""
        data = await self._http.get(f"/marketing/scripts/{script_id}")
        return Script.model_validate(data)

    async def update_script(self, request: UpdateScriptRequest) -> Script:
        """Update a script"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"script_id"})
        data = await self._http.patch(f"/marketing/scripts/{request.script_id}", body)
        return Script.model_validate(data)

    async def create_script_version(self, request: CreateScriptVersionRequest) -> Script:
        """Create a new version of a script"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"script_id"})
        data = await self._http.post(f"/marketing/scripts/{request.script_id}/versions", body)
        return Script.model_validate(data)

    async def get_script_versions(self, script_id: str) -> list[Script]:
        """Get all versions of a script"""
        data = await self._http.get(f"/marketing/scripts/{script_id}/versions")
        return [Script.model_validate(s) for s in data]

    async def delete_script(self, script_id: str) -> DeleteScriptResponse:
        """Delete a script"""
        data = await self._http.delete(f"/marketing/scripts/{script_id}")
        return DeleteScriptResponse.model_validate(data)

    # Analytics
    async def get_analytics_overview(self, request: AnalyticsOverviewRequest) -> AnalyticsOverviewResponse:
        """Get analytics overview"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/analytics/overview?{query}")
        return AnalyticsOverviewResponse.model_validate(data)

    async def get_content_performance(self, request: ContentPerformanceRequest) -> list[ContentPerformanceItem]:
        """Get content performance metrics"""
        params = [
            f"projectSlug={request.project_slug}",
            f"environment={request.environment}",
        ]
        if request.content_type:
            params.append(f"contentType={request.content_type}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/analytics/performance?{query}")
        return [ContentPerformanceItem.model_validate(c) for c in data]

    async def get_trend_analytics(self, request: TrendAnalyticsRequest) -> TrendAnalyticsResponse:
        """Get trend discovery analytics"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/analytics/trends?{query}")
        return TrendAnalyticsResponse.model_validate(data)

    async def get_opportunity_conversion(self, request: OpportunityConversionRequest) -> OpportunityConversionResponse:
        """Get opportunity conversion analytics"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/analytics/conversion?{query}")
        return OpportunityConversionResponse.model_validate(data)

    # Calendar
    async def schedule_content(self, request: ScheduleContentRequest) -> CalendarEntry:
        """Schedule content for publishing"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        body["scheduledFor"] = request.scheduled_for.isoformat()
        data = await self._http.post("/marketing/calendar/schedule", body)
        return CalendarEntry.model_validate(data)

    async def list_calendar_entries(self, request: ListCalendarEntriesRequest) -> list[CalendarEntry]:
        """List scheduled content"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/calendar?{query}")
        return [CalendarEntry.model_validate(e) for e in data]

    async def get_calendar_entry(self, entry_id: str) -> CalendarEntry:
        """Get a single calendar entry by ID"""
        data = await self._http.get(f"/marketing/calendar/{entry_id}")
        return CalendarEntry.model_validate(data)

    async def update_calendar_entry(self, request: UpdateCalendarEntryRequest) -> CalendarEntry:
        """Update a calendar entry"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"entry_id"})
        if request.scheduled_for:
            body["scheduledFor"] = request.scheduled_for.isoformat()
        data = await self._http.patch(f"/marketing/calendar/{request.entry_id}", body)
        return CalendarEntry.model_validate(data)

    async def cancel_calendar_entry(self, entry_id: str) -> CancelCalendarEntryResponse:
        """Cancel a scheduled calendar entry"""
        data = await self._http.post(f"/marketing/calendar/{entry_id}/cancel", {})
        return CancelCalendarEntryResponse.model_validate(data)

    async def mark_content_published(self, request: MarkPublishedRequest) -> CalendarEntry:
        """Mark content as published"""
        body = {}
        if request.published_at:
            body["publishedAt"] = request.published_at.isoformat()
        data = await self._http.post(f"/marketing/calendar/{request.entry_id}/published", body)
        return CalendarEntry.model_validate(data)

    # Assets
    async def create_asset_job(self, request: CreateAssetJobRequest) -> AssetJob:
        """Create an asset generation job"""
        data = await self._http.post("/marketing/assets/jobs", request.model_dump(by_alias=True, exclude_none=True))
        return AssetJob.model_validate(data)

    async def list_asset_jobs(self, request: ListAssetJobsRequest) -> list[AssetJob]:
        """List asset jobs"""
        params = [f"projectSlug={request.project_slug}"]
        if request.content_id:
            params.append(f"contentId={request.content_id}")
        if request.status:
            params.append(f"status={request.status}")
        if request.job_type:
            params.append(f"jobType={request.job_type}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/assets/jobs?{query}")
        return [AssetJob.model_validate(j) for j in data]

    async def get_asset_job(self, job_id: str) -> AssetJob:
        """Get an asset job by ID"""
        data = await self._http.get(f"/marketing/assets/jobs/{job_id}")
        return AssetJob.model_validate(data)

    async def update_asset_job_status(self, request: UpdateAssetJobStatusRequest) -> AssetJob:
        """Update asset job status"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"job_id"})
        data = await self._http.patch(f"/marketing/assets/jobs/{request.job_id}/status", body)
        return AssetJob.model_validate(data)

    async def retry_asset_job(self, job_id: str) -> AssetJob:
        """Retry a failed asset job"""
        data = await self._http.post(f"/marketing/assets/jobs/{job_id}/retry", {})
        return AssetJob.model_validate(data)

    async def cancel_asset_job(self, job_id: str) -> AssetJob:
        """Cancel an asset job"""
        data = await self._http.post(f"/marketing/assets/jobs/{job_id}/cancel", {})
        return AssetJob.model_validate(data)

    # Settings
    async def get_settings(self, request: GetSettingsRequest) -> MarketingSettings:
        """Get marketing settings for a project"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/settings?{query}")
        return MarketingSettings.model_validate(data)

    async def update_settings(self, request: UpdateSettingsRequest) -> UpdateSettingsResponse:
        """Update marketing settings"""
        data = await self._http.post("/marketing/settings", request.model_dump(by_alias=True, exclude_none=True))
        return UpdateSettingsResponse.model_validate(data)

    # Usage
    async def get_current_usage(self, request: GetCurrentUsageRequest) -> CurrentUsageResponse:
        """Get current period usage"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/usage/current?{query}")
        return CurrentUsageResponse.model_validate(data)

    async def get_usage_history(self, request: GetUsageHistoryRequest) -> list[MarketingUsage]:
        """Get usage history"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")
        if request.limit:
            params.append(f"limit={request.limit}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/usage/history?{query}")
        return [MarketingUsage.model_validate(u) for u in data]

    async def get_total_usage(self, request: GetTotalUsageRequest) -> TotalUsageResponse:
        """Get total usage across all periods"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.start_date:
            params.append(f"startDate={request.start_date.isoformat()}")
        if request.end_date:
            params.append(f"endDate={request.end_date.isoformat()}")

        query = "&".join(params)
        data = await self._http.get(f"/marketing/usage/total?{query}")
        return TotalUsageResponse.model_validate(data)

    async def record_usage(self, request: RecordUsageRequest) -> MarketingUsage:
        """Record usage (typically called internally)"""
        data = await self._http.post("/marketing/usage/record", request.model_dump(by_alias=True, exclude_none=True))
        return MarketingUsage.model_validate(data)
