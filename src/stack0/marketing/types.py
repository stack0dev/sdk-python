"""
Type definitions for Stack0 Marketing API
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


MarketingEnvironment = Literal["sandbox", "production"]
ContentStatus = Literal[
    "draft", "pending_review", "approved", "rejected",
    "publishing", "published", "failed", "archived"
]
TrendStatus = Literal["discovered", "analyzing", "active", "declining", "expired"]
ContentType = Literal[
    "tiktok_slideshow", "instagram_reel", "youtube_short",
    "blog_post", "twitter_thread"
]
ApprovalStatus = Literal["pending", "approved", "rejected"]
AssetJobStatus = Literal["pending", "processing", "completed", "failed"]
AssetJobType = Literal["slide_generation", "video_assembly"]


# Trends
class Trend(BaseModel):
    """Marketing trend"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    keyword: str
    source: str
    category: str | None = None
    search_volume: int | None = Field(default=None, alias="searchVolume")
    growth_rate: float | None = Field(default=None, alias="growthRate")
    trend_score: float = Field(alias="trendScore")
    status: TrendStatus
    source_data: dict[str, Any] | None = Field(default=None, alias="sourceData")
    first_seen_at: datetime = Field(alias="firstSeenAt")
    last_updated_at: datetime = Field(alias="lastUpdatedAt")
    expires_at: datetime | None = Field(default=None, alias="expiresAt")
    created_at: datetime = Field(alias="createdAt")


class DiscoverTrendsRequest(BaseModel):
    """Request to discover trends"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment


class DiscoverTrendsResponse(BaseModel):
    """Response from discovering trends"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    trends_discovered: int = Field(alias="trendsDiscovered")
    trends: list[Trend]


class ListTrendsRequest(BaseModel):
    """Request to list trends"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    status: TrendStatus | None = None
    limit: int | None = None


class UpdateTrendStatusRequest(BaseModel):
    """Request to update trend status"""
    model_config = ConfigDict(populate_by_name=True)

    trend_id: str = Field(alias="trendId")
    status: TrendStatus


class UpdateTrendStatusResponse(BaseModel):
    """Response from updating trend status"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool


# Opportunities
class Opportunity(BaseModel):
    """Content opportunity"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    title: str
    description: str | None = None
    content_type: ContentType = Field(alias="contentType")
    opportunity_score: float = Field(alias="opportunityScore")
    estimated_views: int | None = Field(default=None, alias="estimatedViews")
    confidence_level: float | None = Field(default=None, alias="confidenceLevel")
    trend_ids: list[str] | None = Field(default=None, alias="trendIds")
    reasoning: str | None = None
    suggested_angle: str | None = Field(default=None, alias="suggestedAngle")
    target_audience: str | None = Field(default=None, alias="targetAudience")
    content_id: str | None = Field(default=None, alias="contentId")
    status: str
    used_at: datetime | None = Field(default=None, alias="usedAt")
    created_at: datetime = Field(alias="createdAt")
    expires_at: datetime | None = Field(default=None, alias="expiresAt")


class GenerateOpportunitiesRequest(BaseModel):
    """Request to generate opportunities"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment


class GenerateOpportunitiesResponse(BaseModel):
    """Response from generating opportunities"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    opportunities_generated: int = Field(alias="opportunitiesGenerated")
    opportunities: list[Opportunity]


class ListOpportunitiesRequest(BaseModel):
    """Request to list opportunities"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    status: str | None = None
    limit: int | None = None


class DismissOpportunityRequest(BaseModel):
    """Request to dismiss an opportunity"""
    model_config = ConfigDict(populate_by_name=True)

    opportunity_id: str = Field(alias="opportunityId")


# Content
class AssetUrls(BaseModel):
    """Asset URLs for content"""
    model_config = ConfigDict(populate_by_name=True)

    slides: list[str] | None = None
    video: str | None = None
    thumbnail: str | None = None
    captions: str | None = None


class Content(BaseModel):
    """Marketing content"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    content_type: ContentType = Field(alias="contentType")
    title: str
    description: str | None = None
    opportunity_id: str | None = Field(default=None, alias="opportunityId")
    script_id: str | None = Field(default=None, alias="scriptId")
    asset_urls: AssetUrls | None = Field(default=None, alias="assetUrls")
    duration: int | None = None
    slide_count: int | None = Field(default=None, alias="slideCount")
    file_size: int | None = Field(default=None, alias="fileSize")
    platform_data: dict[str, Any] | None = Field(default=None, alias="platformData")
    status: ContentStatus
    approval_status: ApprovalStatus = Field(alias="approvalStatus")
    reviewed_by_user_id: str | None = Field(default=None, alias="reviewedByUserId")
    reviewed_at: datetime | None = Field(default=None, alias="reviewedAt")
    review_notes: str | None = Field(default=None, alias="reviewNotes")
    published_at: datetime | None = Field(default=None, alias="publishedAt")
    published_url: str | None = Field(default=None, alias="publishedUrl")
    views: int | None = None
    likes: int | None = None
    shares: int | None = None
    comments: int | None = None
    credits_used: int | None = Field(default=None, alias="creditsUsed")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")


class CreateContentRequest(BaseModel):
    """Request to create content"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    content_type: ContentType = Field(alias="contentType")
    title: str
    description: str | None = None
    opportunity_id: str | None = Field(default=None, alias="opportunityId")
    script_id: str | None = Field(default=None, alias="scriptId")


class ListContentRequest(BaseModel):
    """Request to list content"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    status: ContentStatus | None = None
    content_type: ContentType | None = Field(default=None, alias="contentType")
    approval_status: ApprovalStatus | None = Field(default=None, alias="approvalStatus")
    limit: int | None = None
    offset: int | None = None


class UpdateContentRequest(BaseModel):
    """Request to update content"""
    model_config = ConfigDict(populate_by_name=True)

    content_id: str = Field(alias="contentId")
    title: str | None = None
    description: str | None = None
    status: ContentStatus | None = None
    asset_urls: AssetUrls | None = Field(default=None, alias="assetUrls")
    platform_data: dict[str, Any] | None = Field(default=None, alias="platformData")
    published_url: str | None = Field(default=None, alias="publishedUrl")


class ApproveContentRequest(BaseModel):
    """Request to approve content"""
    model_config = ConfigDict(populate_by_name=True)

    content_id: str = Field(alias="contentId")
    review_notes: str | None = Field(default=None, alias="reviewNotes")


class RejectContentRequest(BaseModel):
    """Request to reject content"""
    model_config = ConfigDict(populate_by_name=True)

    content_id: str = Field(alias="contentId")
    review_notes: str = Field(alias="reviewNotes")


# Scripts
class ScriptSlide(BaseModel):
    """Script slide"""
    model_config = ConfigDict(populate_by_name=True)

    order: int
    text: str
    voiceover_text: str = Field(alias="voiceoverText")
    duration: int
    visual_style: str | None = Field(default=None, alias="visualStyle")


class Script(BaseModel):
    """Content script"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    content_id: str | None = Field(default=None, alias="contentId")
    hook: str
    slides: list[ScriptSlide]
    cta: str
    prompt: str | None = None
    model: str | None = None
    tokens_used: int | None = Field(default=None, alias="tokensUsed")
    generation_time_ms: int | None = Field(default=None, alias="generationTimeMs")
    version: int
    previous_version_id: str | None = Field(default=None, alias="previousVersionId")
    created_at: datetime = Field(alias="createdAt")


class CreateScriptRequest(BaseModel):
    """Request to create a script"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    content_id: str | None = Field(default=None, alias="contentId")
    hook: str
    slides: list[ScriptSlide]
    cta: str
    prompt: str | None = None
    model: str | None = None
    tokens_used: int | None = Field(default=None, alias="tokensUsed")
    generation_time_ms: int | None = Field(default=None, alias="generationTimeMs")


class ListScriptsRequest(BaseModel):
    """Request to list scripts"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    content_id: str | None = Field(default=None, alias="contentId")
    limit: int | None = None


class UpdateScriptRequest(BaseModel):
    """Request to update a script"""
    model_config = ConfigDict(populate_by_name=True)

    script_id: str = Field(alias="scriptId")
    hook: str | None = None
    slides: list[ScriptSlide] | None = None
    cta: str | None = None


class CreateScriptVersionRequest(BaseModel):
    """Request to create a script version"""
    model_config = ConfigDict(populate_by_name=True)

    script_id: str = Field(alias="scriptId")
    hook: str
    slides: list[ScriptSlide]
    cta: str
    prompt: str | None = None
    model: str | None = None
    tokens_used: int | None = Field(default=None, alias="tokensUsed")
    generation_time_ms: int | None = Field(default=None, alias="generationTimeMs")


class DeleteScriptResponse(BaseModel):
    """Response from deleting a script"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool


# Analytics
class AnalyticsOverviewRequest(BaseModel):
    """Request for analytics overview"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    start_date: datetime | None = Field(default=None, alias="startDate")
    end_date: datetime | None = Field(default=None, alias="endDate")


class Engagement(BaseModel):
    """Engagement metrics"""
    model_config = ConfigDict(populate_by_name=True)

    views: int
    likes: int
    shares: int
    comments: int


class ContentByType(BaseModel):
    """Content count by type"""
    model_config = ConfigDict(populate_by_name=True)

    content_type: ContentType = Field(alias="contentType")
    count: int


class ContentByStatus(BaseModel):
    """Content count by status"""
    model_config = ConfigDict(populate_by_name=True)

    status: ContentStatus
    count: int


class AnalyticsOverviewResponse(BaseModel):
    """Analytics overview response"""
    model_config = ConfigDict(populate_by_name=True)

    total_content: int = Field(alias="totalContent")
    published_content: int = Field(alias="publishedContent")
    draft_content: int = Field(alias="draftContent")
    engagement: Engagement
    content_by_type: list[ContentByType] = Field(alias="contentByType")
    content_by_status: list[ContentByStatus] = Field(alias="contentByStatus")


class ContentPerformanceRequest(BaseModel):
    """Request for content performance"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment
    content_type: ContentType | None = Field(default=None, alias="contentType")
    limit: int | None = None


class ContentPerformanceItem(BaseModel):
    """Content performance item"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str
    content_type: ContentType = Field(alias="contentType")
    views: int | None = None
    likes: int | None = None
    shares: int | None = None
    comments: int | None = None
    published_at: datetime | None = Field(default=None, alias="publishedAt")
    engagement_rate: float = Field(alias="engagementRate")


class TrendAnalyticsRequest(BaseModel):
    """Request for trend analytics"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    start_date: datetime | None = Field(default=None, alias="startDate")
    end_date: datetime | None = Field(default=None, alias="endDate")


class TrendsByStatus(BaseModel):
    """Trends by status"""
    model_config = ConfigDict(populate_by_name=True)

    status: TrendStatus
    count: int


class TrendsBySource(BaseModel):
    """Trends by source"""
    model_config = ConfigDict(populate_by_name=True)

    source: str
    count: int


class TrendAnalyticsResponse(BaseModel):
    """Trend analytics response"""
    model_config = ConfigDict(populate_by_name=True)

    total_trends: int = Field(alias="totalTrends")
    trends_by_status: list[TrendsByStatus] = Field(alias="trendsByStatus")
    trends_by_source: list[TrendsBySource] = Field(alias="trendsBySource")


class OpportunityConversionRequest(BaseModel):
    """Request for opportunity conversion analytics"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    start_date: datetime | None = Field(default=None, alias="startDate")
    end_date: datetime | None = Field(default=None, alias="endDate")


class OpportunitiesByStatus(BaseModel):
    """Opportunities by status"""
    model_config = ConfigDict(populate_by_name=True)

    status: str
    count: int


class OpportunityConversionResponse(BaseModel):
    """Opportunity conversion response"""
    model_config = ConfigDict(populate_by_name=True)

    total_opportunities: int = Field(alias="totalOpportunities")
    generated_content: int = Field(alias="generatedContent")
    conversion_rate: float = Field(alias="conversionRate")
    opportunities_by_status: list[OpportunitiesByStatus] = Field(alias="opportunitiesByStatus")


# Calendar
class CalendarEntry(BaseModel):
    """Calendar entry"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    content_id: str = Field(alias="contentId")
    scheduled_for: datetime = Field(alias="scheduledFor")
    timezone: str
    auto_publish: bool = Field(alias="autoPublish")
    notify_user: bool = Field(alias="notifyUser")
    publish_attempted: bool = Field(alias="publishAttempted")
    published_at: datetime | None = Field(alias="publishedAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(alias="updatedAt")


class ScheduleContentRequest(BaseModel):
    """Request to schedule content"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    content_id: str = Field(alias="contentId")
    scheduled_for: datetime = Field(alias="scheduledFor")
    timezone: str | None = None
    auto_publish: bool | None = Field(default=None, alias="autoPublish")
    notify_user: bool | None = Field(default=None, alias="notifyUser")


class ListCalendarEntriesRequest(BaseModel):
    """Request to list calendar entries"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    start_date: datetime | None = Field(default=None, alias="startDate")
    end_date: datetime | None = Field(default=None, alias="endDate")
    limit: int | None = None
    offset: int | None = None


class UpdateCalendarEntryRequest(BaseModel):
    """Request to update a calendar entry"""
    model_config = ConfigDict(populate_by_name=True)

    entry_id: str = Field(alias="entryId")
    scheduled_for: datetime | None = Field(default=None, alias="scheduledFor")
    timezone: str | None = None
    auto_publish: bool | None = Field(default=None, alias="autoPublish")
    notify_user: bool | None = Field(default=None, alias="notifyUser")


class CancelCalendarEntryResponse(BaseModel):
    """Response from canceling a calendar entry"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool


class MarkPublishedRequest(BaseModel):
    """Request to mark content as published"""
    model_config = ConfigDict(populate_by_name=True)

    entry_id: str = Field(alias="entryId")
    published_at: datetime | None = Field(default=None, alias="publishedAt")


# Asset Jobs
class AssetJob(BaseModel):
    """Asset generation job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    content_id: str = Field(alias="contentId")
    job_type: AssetJobType = Field(alias="jobType")
    status: AssetJobStatus
    input: dict[str, Any] | None = None
    output: dict[str, Any] | None = None
    error: str | None = None
    attempts: int
    max_attempts: int = Field(alias="maxAttempts")
    started_at: datetime | None = Field(alias="startedAt")
    completed_at: datetime | None = Field(alias="completedAt")
    created_at: datetime = Field(alias="createdAt")


class CreateAssetJobRequest(BaseModel):
    """Request to create an asset job"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    content_id: str = Field(alias="contentId")
    job_type: AssetJobType = Field(alias="jobType")
    input: dict[str, Any] | None = None


class ListAssetJobsRequest(BaseModel):
    """Request to list asset jobs"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    content_id: str | None = Field(default=None, alias="contentId")
    status: AssetJobStatus | None = None
    job_type: AssetJobType | None = Field(default=None, alias="jobType")
    limit: int | None = None
    offset: int | None = None


class UpdateAssetJobStatusRequest(BaseModel):
    """Request to update asset job status"""
    model_config = ConfigDict(populate_by_name=True)

    job_id: str = Field(alias="jobId")
    status: AssetJobStatus
    output: dict[str, Any] | None = None
    error: str | None = None


class RetryAssetJobResponse(BaseModel):
    """Response from retrying an asset job"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool


class CancelAssetJobResponse(BaseModel):
    """Response from canceling an asset job"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool


# Settings
class MarketingSettings(BaseModel):
    """Marketing settings"""
    model_config = ConfigDict(populate_by_name=True)

    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    target_audience: str | None = Field(alias="targetAudience")
    brand_voice: str | None = Field(alias="brandVoice")
    content_themes: list[str] = Field(alias="contentThemes")
    avoid_topics: list[str] = Field(alias="avoidTopics")
    preferred_platforms: list[str] = Field(alias="preferredPlatforms")
    preferred_post_times: dict[str, Any] | None = Field(alias="preferredPostTimes")
    notify_on_new_opportunities: bool = Field(alias="notifyOnNewOpportunities")
    notify_on_content_ready: bool = Field(alias="notifyOnContentReady")
    notification_email: str | None = Field(alias="notificationEmail")
    notification_slack_webhook: str | None = Field(alias="notificationSlackWebhook")
    monitored_keywords: list[str] = Field(alias="monitoredKeywords")
    monitored_subreddits: list[str] = Field(alias="monitoredSubreddits")
    custom_instructions: str | None = Field(alias="customInstructions")


class GetSettingsRequest(BaseModel):
    """Request to get settings"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None


class UpdateSettingsRequest(BaseModel):
    """Request to update settings"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    target_audience: str | None = Field(default=None, alias="targetAudience")
    brand_voice: str | None = Field(default=None, alias="brandVoice")
    content_themes: list[str] | None = Field(default=None, alias="contentThemes")
    avoid_topics: list[str] | None = Field(default=None, alias="avoidTopics")
    preferred_platforms: list[str] | None = Field(default=None, alias="preferredPlatforms")
    monitored_keywords: list[str] | None = Field(default=None, alias="monitoredKeywords")
    monitored_subreddits: list[str] | None = Field(default=None, alias="monitoredSubreddits")
    custom_instructions: str | None = Field(default=None, alias="customInstructions")


class UpdateSettingsResponse(BaseModel):
    """Response from updating settings"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    created: bool


# Usage
class MarketingUsage(BaseModel):
    """Marketing usage"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: MarketingEnvironment
    period_start: datetime = Field(alias="periodStart")
    period_end: datetime = Field(alias="periodEnd")
    content_generated: int = Field(alias="contentGenerated")
    tiktok_videos_generated: int = Field(alias="tiktokVideosGenerated")
    ai_scripts_generated: int = Field(alias="aiScriptsGenerated")
    ai_tokens_used: int = Field(alias="aiTokensUsed")
    slides_generated: int = Field(alias="slidesGenerated")
    videos_assembled: int = Field(alias="videosAssembled")
    credits_used: int = Field(alias="creditsUsed")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(alias="updatedAt")


class GetCurrentUsageRequest(BaseModel):
    """Request to get current usage"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None


class CurrentUsageResponse(BaseModel):
    """Current usage response"""
    model_config = ConfigDict(populate_by_name=True)

    period_start: datetime = Field(alias="periodStart")
    period_end: datetime = Field(alias="periodEnd")
    content_generated: int = Field(alias="contentGenerated")
    tiktok_videos_generated: int = Field(alias="tiktokVideosGenerated")
    ai_scripts_generated: int = Field(alias="aiScriptsGenerated")
    ai_tokens_used: int = Field(alias="aiTokensUsed")
    slides_generated: int = Field(alias="slidesGenerated")
    videos_assembled: int = Field(alias="videosAssembled")
    credits_used: int = Field(alias="creditsUsed")


class GetUsageHistoryRequest(BaseModel):
    """Request to get usage history"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    start_date: datetime | None = Field(default=None, alias="startDate")
    end_date: datetime | None = Field(default=None, alias="endDate")
    limit: int | None = None


class GetTotalUsageRequest(BaseModel):
    """Request to get total usage"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    start_date: datetime | None = Field(default=None, alias="startDate")
    end_date: datetime | None = Field(default=None, alias="endDate")


class TotalUsageResponse(BaseModel):
    """Total usage response"""
    model_config = ConfigDict(populate_by_name=True)

    content_generated: int = Field(alias="contentGenerated")
    tiktok_videos_generated: int = Field(alias="tiktokVideosGenerated")
    ai_scripts_generated: int = Field(alias="aiScriptsGenerated")
    ai_tokens_used: int = Field(alias="aiTokensUsed")
    slides_generated: int = Field(alias="slidesGenerated")
    videos_assembled: int = Field(alias="videosAssembled")
    credits_used: int = Field(alias="creditsUsed")


class RecordUsageRequest(BaseModel):
    """Request to record usage"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: MarketingEnvironment | None = None
    content_generated: int | None = Field(default=None, alias="contentGenerated")
    tiktok_videos_generated: int | None = Field(default=None, alias="tiktokVideosGenerated")
    ai_scripts_generated: int | None = Field(default=None, alias="aiScriptsGenerated")
    ai_tokens_used: int | None = Field(default=None, alias="aiTokensUsed")
    slides_generated: int | None = Field(default=None, alias="slidesGenerated")
    videos_assembled: int | None = Field(default=None, alias="videosAssembled")
    credits_used: int | None = Field(default=None, alias="creditsUsed")
