"""
Type definitions for Stack0 CDN API
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


# Asset types
AssetStatus = Literal["pending", "processing", "ready", "failed", "deleted"]
AssetType = Literal["image", "video", "audio", "document", "other"]


class Asset(BaseModel):
    """CDN asset"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    filename: str
    original_filename: str = Field(alias="originalFilename")
    mime_type: str = Field(alias="mimeType")
    size: int
    type: AssetType
    s3_key: str = Field(alias="s3Key")
    cdn_url: str = Field(alias="cdnUrl")
    width: int | None = None
    height: int | None = None
    duration: float | None = None
    status: AssetStatus
    folder: str | None = None
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    alt: str | None = None
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")


# Image watermark types
ImageWatermarkPosition = Literal[
    "top-left", "top-center", "top-right",
    "center-left", "center", "center-right",
    "bottom-left", "bottom-center", "bottom-right"
]
ImageWatermarkSizingMode = Literal["absolute", "relative"]


class ImageWatermarkConfig(BaseModel):
    """Configuration for applying a watermark to an uploaded image"""
    model_config = ConfigDict(populate_by_name=True)

    asset_id: str | None = Field(default=None, alias="assetId")
    url: str | None = None
    position: ImageWatermarkPosition | None = None
    offset_x: int | None = Field(default=None, alias="offsetX")
    offset_y: int | None = Field(default=None, alias="offsetY")
    sizing_mode: ImageWatermarkSizingMode | None = Field(default=None, alias="sizingMode")
    width: int | None = None
    height: int | None = None
    opacity: int | None = None
    rotation: int | None = None
    tile: bool | None = None
    tile_spacing: int | None = Field(default=None, alias="tileSpacing")
    border_radius: int | None = Field(default=None, alias="borderRadius")


class UploadUrlRequest(BaseModel):
    """Request to get upload URL"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    filename: str
    mime_type: str = Field(alias="mimeType")
    size: int
    folder: str | None = None
    metadata: dict[str, Any] | None = None
    watermark: ImageWatermarkConfig | None = None


class UploadUrlResponse(BaseModel):
    """Response with upload URL"""
    model_config = ConfigDict(populate_by_name=True)

    upload_url: str = Field(alias="uploadUrl")
    asset_id: str = Field(alias="assetId")
    cdn_url: str = Field(alias="cdnUrl")
    expires_at: datetime = Field(alias="expiresAt")


class UpdateAssetRequest(BaseModel):
    """Request to update asset"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    filename: str | None = None
    folder: str | None = None
    tags: list[str] | None = None
    alt: str | None = None
    metadata: dict[str, Any] | None = None


class DeleteAssetsResponse(BaseModel):
    """Response from deleting multiple assets"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    deleted_count: int = Field(alias="deletedCount")


class ListAssetsRequest(BaseModel):
    """Request to list assets"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    folder: str | None = None
    type: AssetType | None = None
    status: AssetStatus | None = None
    search: str | None = None
    tags: list[str] | None = None
    sort_by: Literal["createdAt", "filename", "size", "type"] | None = Field(default=None, alias="sortBy")
    sort_order: Literal["asc", "desc"] | None = Field(default=None, alias="sortOrder")
    limit: int | None = None
    offset: int | None = None


class ListAssetsResponse(BaseModel):
    """Response from listing assets"""
    model_config = ConfigDict(populate_by_name=True)

    assets: list[Asset]
    total: int
    has_more: bool = Field(alias="hasMore")


class MoveAssetsRequest(BaseModel):
    """Request to move assets"""
    model_config = ConfigDict(populate_by_name=True)

    asset_ids: list[str] = Field(alias="assetIds")
    folder: str | None


class MoveAssetsResponse(BaseModel):
    """Response from moving assets"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    moved_count: int = Field(alias="movedCount")


class TransformOptions(BaseModel):
    """Image transformation options"""
    model_config = ConfigDict(populate_by_name=True)

    width: int | None = None
    height: int | None = None
    fit: Literal["cover", "contain", "fill", "inside", "outside"] | None = None
    format: Literal["webp", "jpeg", "png", "avif", "auto"] | None = None
    quality: int | None = None
    crop: Literal["attention", "entropy", "center", "top", "bottom", "left", "right"] | None = None
    crop_x: int | None = Field(default=None, alias="cropX")
    crop_y: int | None = Field(default=None, alias="cropY")
    crop_width: int | None = Field(default=None, alias="cropWidth")
    crop_height: int | None = Field(default=None, alias="cropHeight")
    blur: float | None = None
    sharpen: float | None = None
    brightness: int | None = None
    saturation: int | None = None
    grayscale: bool | None = None
    rotate: int | None = None
    flip: bool | None = None
    flop: bool | None = None


# Folder types
class FolderTreeNode(BaseModel):
    """Folder tree node"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    path: str
    asset_count: int = Field(alias="assetCount")
    children: list[FolderTreeNode]


class Folder(BaseModel):
    """Folder"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    path: str
    parent_id: str | None = Field(default=None, alias="parentId")
    asset_count: int = Field(alias="assetCount")
    total_size: int = Field(alias="totalSize")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")


class GetFolderTreeRequest(BaseModel):
    """Request to get folder tree"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    max_depth: int | None = Field(default=None, alias="maxDepth")


class CreateFolderRequest(BaseModel):
    """Request to create folder"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    name: str
    parent_id: str | None = Field(default=None, alias="parentId")


class UpdateFolderRequest(BaseModel):
    """Request to update folder"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str | None = None


class ListFoldersRequest(BaseModel):
    """Request to list folders"""
    model_config = ConfigDict(populate_by_name=True)

    parent_id: str | None = Field(default=None, alias="parentId")
    limit: int | None = None
    offset: int | None = None
    search: str | None = None


class FolderListItem(BaseModel):
    """Folder list item"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    path: str
    parent_id: str | None = Field(default=None, alias="parentId")
    asset_count: int = Field(alias="assetCount")
    total_size: int = Field(alias="totalSize")
    created_at: datetime = Field(alias="createdAt")


class ListFoldersResponse(BaseModel):
    """Response from listing folders"""
    model_config = ConfigDict(populate_by_name=True)

    folders: list[FolderListItem]
    total: int
    has_more: bool = Field(alias="hasMore")


class MoveFolderRequest(BaseModel):
    """Request to move folder"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    new_parent_id: str | None = Field(alias="newParentId")


class MoveFolderResponse(BaseModel):
    """Response from moving folder"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool


# Video transcoding types
VideoQuality = Literal["360p", "480p", "720p", "1080p", "1440p", "2160p"]
VideoCodec = Literal["h264", "h265"]
VideoOutputFormat = Literal["hls", "mp4"]
TranscodingStatus = Literal["pending", "queued", "processing", "completed", "failed", "cancelled"]


class VideoVariant(BaseModel):
    """Video variant configuration"""
    model_config = ConfigDict(populate_by_name=True)

    quality: VideoQuality
    codec: VideoCodec | None = None
    bitrate: int | None = None


class WatermarkOptions(BaseModel):
    """Video watermark options"""
    model_config = ConfigDict(populate_by_name=True)

    type: Literal["image", "text"]
    image_asset_id: str | None = Field(default=None, alias="imageAssetId")
    text: str | None = None
    position: Literal["top-left", "top-right", "bottom-left", "bottom-right", "center"]
    opacity: float | None = None


class TrimOptions(BaseModel):
    """Video trim options"""
    model_config = ConfigDict(populate_by_name=True)

    start: float
    end: float


class TranscodeVideoRequest(BaseModel):
    """Request to transcode video"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    asset_id: str = Field(alias="assetId")
    output_format: VideoOutputFormat = Field(alias="outputFormat")
    variants: list[VideoVariant]
    watermark: WatermarkOptions | None = None
    trim: TrimOptions | None = None
    webhook_url: str | None = Field(default=None, alias="webhookUrl")


class TranscodeJob(BaseModel):
    """Transcode job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    asset_id: str = Field(alias="assetId")
    status: TranscodingStatus
    output_format: VideoOutputFormat = Field(alias="outputFormat")
    variants: list[VideoVariant]
    progress: int | None = None
    error: str | None = None
    media_convert_job_id: str | None = Field(default=None, alias="mediaConvertJobId")
    created_at: datetime = Field(alias="createdAt")
    started_at: datetime | None = Field(default=None, alias="startedAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class ListJobsRequest(BaseModel):
    """Request to list transcode jobs"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    asset_id: str | None = Field(default=None, alias="assetId")
    status: TranscodingStatus | None = None
    limit: int | None = None
    offset: int | None = None


class ListJobsResponse(BaseModel):
    """Response from listing transcode jobs"""
    model_config = ConfigDict(populate_by_name=True)

    jobs: list[TranscodeJob]
    total: int
    has_more: bool = Field(alias="hasMore")


class Mp4Url(BaseModel):
    """MP4 URL with quality"""
    model_config = ConfigDict(populate_by_name=True)

    quality: VideoQuality
    url: str


class VideoThumbnailInfo(BaseModel):
    """Video thumbnail info"""
    model_config = ConfigDict(populate_by_name=True)

    url: str
    timestamp: float
    width: int
    height: int


class StreamingUrls(BaseModel):
    """Streaming URLs"""
    model_config = ConfigDict(populate_by_name=True)

    hls_url: str | None = Field(default=None, alias="hlsUrl")
    mp4_urls: list[Mp4Url] = Field(alias="mp4Urls")
    thumbnails: list[VideoThumbnailInfo]


class ThumbnailRequest(BaseModel):
    """Request to get thumbnail"""
    model_config = ConfigDict(populate_by_name=True)

    asset_id: str = Field(alias="assetId")
    timestamp: float
    width: int | None = None
    format: Literal["jpg", "png", "webp"] | None = None


class ThumbnailResponse(BaseModel):
    """Thumbnail response"""
    model_config = ConfigDict(populate_by_name=True)

    url: str
    timestamp: float
    width: int
    height: int


class RegenerateThumbnailRequest(BaseModel):
    """Request to regenerate thumbnail"""
    model_config = ConfigDict(populate_by_name=True)

    asset_id: str = Field(alias="assetId")
    timestamp: float
    width: int | None = None
    format: Literal["jpg", "png", "webp"] | None = None


class RegenerateThumbnailResponse(BaseModel):
    """Regenerate thumbnail response"""
    model_config = ConfigDict(populate_by_name=True)

    id: str | None = None
    asset_id: str = Field(alias="assetId")
    timestamp: float
    url: str | None = None
    width: int | None = None
    height: int | None = None
    format: str
    status: str | None = None


class ExtractAudioRequest(BaseModel):
    """Request to extract audio"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    asset_id: str = Field(alias="assetId")
    format: Literal["mp3", "aac", "wav"]
    bitrate: int | None = None


class ExtractAudioResponse(BaseModel):
    """Extract audio response"""
    model_config = ConfigDict(populate_by_name=True)

    job_id: str = Field(alias="jobId")
    status: TranscodingStatus


# GIF types
GifStatus = Literal["pending", "processing", "completed", "failed"]


class GenerateGifRequest(BaseModel):
    """Request to generate GIF"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    asset_id: str = Field(alias="assetId")
    start_time: float | None = Field(default=None, alias="startTime")
    duration: float | None = None
    width: int | None = None
    fps: int | None = None
    optimize_palette: bool | None = Field(default=None, alias="optimizePalette")


class VideoGif(BaseModel):
    """Video GIF"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    asset_id: str = Field(alias="assetId")
    start_time: float = Field(alias="startTime")
    duration: float
    fps: int
    url: str | None = None
    width: int | None = None
    height: int | None = None
    size_bytes: int | None = Field(default=None, alias="sizeBytes")
    frame_count: int | None = Field(default=None, alias="frameCount")
    status: GifStatus
    error_message: str | None = Field(default=None, alias="errorMessage")
    created_at: datetime = Field(alias="createdAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class ListGifsRequest(BaseModel):
    """Request to list GIFs"""
    model_config = ConfigDict(populate_by_name=True)

    asset_id: str = Field(alias="assetId")


# Private files types
PrivateFileStatus = Literal["pending", "ready", "failed", "deleted"]


class PrivateFile(BaseModel):
    """Private file"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    filename: str
    original_filename: str = Field(alias="originalFilename")
    mime_type: str = Field(alias="mimeType")
    size: int
    s3_key: str = Field(alias="s3Key")
    folder: str | None = None
    description: str | None = None
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    status: PrivateFileStatus
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")


class PrivateUploadUrlRequest(BaseModel):
    """Request to get private upload URL"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    filename: str
    mime_type: str = Field(alias="mimeType")
    size: int
    folder: str | None = None
    description: str | None = None
    metadata: dict[str, Any] | None = None


class PrivateUploadUrlResponse(BaseModel):
    """Private upload URL response"""
    model_config = ConfigDict(populate_by_name=True)

    upload_url: str = Field(alias="uploadUrl")
    file_id: str = Field(alias="fileId")
    expires_at: datetime = Field(alias="expiresAt")


class PrivateDownloadUrlRequest(BaseModel):
    """Request to get private download URL"""
    model_config = ConfigDict(populate_by_name=True)

    file_id: str = Field(alias="fileId")
    expires_in: int | None = Field(default=None, alias="expiresIn")


class PrivateDownloadUrlResponse(BaseModel):
    """Private download URL response"""
    model_config = ConfigDict(populate_by_name=True)

    download_url: str = Field(alias="downloadUrl")
    expires_at: datetime = Field(alias="expiresAt")


class ListPrivateFilesRequest(BaseModel):
    """Request to list private files"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    folder: str | None = None
    status: PrivateFileStatus | None = None
    search: str | None = None
    sort_by: Literal["createdAt", "filename", "size"] | None = Field(default=None, alias="sortBy")
    sort_order: Literal["asc", "desc"] | None = Field(default=None, alias="sortOrder")
    limit: int | None = None
    offset: int | None = None


class ListPrivateFilesResponse(BaseModel):
    """Response from listing private files"""
    model_config = ConfigDict(populate_by_name=True)

    files: list[PrivateFile]
    total: int
    has_more: bool = Field(alias="hasMore")


class UpdatePrivateFileRequest(BaseModel):
    """Request to update private file"""
    model_config = ConfigDict(populate_by_name=True)

    file_id: str = Field(alias="fileId")
    description: str | None = None
    folder: str | None = None
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None


class MovePrivateFilesRequest(BaseModel):
    """Request to move private files"""
    model_config = ConfigDict(populate_by_name=True)

    file_ids: list[str] = Field(alias="fileIds")
    folder: str | None


class MovePrivateFilesResponse(BaseModel):
    """Response from moving private files"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    moved_count: int = Field(alias="movedCount")


# Bundle types
BundleStatus = Literal["pending", "processing", "ready", "failed", "expired"]


class DownloadBundle(BaseModel):
    """Download bundle"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    description: str | None = None
    asset_ids: list[str] | None = Field(default=None, alias="assetIds")
    private_file_ids: list[str] | None = Field(default=None, alias="privateFileIds")
    s3_key: str | None = Field(default=None, alias="s3Key")
    size: int | None = None
    file_count: int | None = Field(default=None, alias="fileCount")
    status: BundleStatus
    error: str | None = None
    expires_at: datetime | None = Field(default=None, alias="expiresAt")
    created_at: datetime = Field(alias="createdAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class CreateBundleRequest(BaseModel):
    """Request to create bundle"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    name: str
    description: str | None = None
    asset_ids: list[str] | None = Field(default=None, alias="assetIds")
    private_file_ids: list[str] | None = Field(default=None, alias="privateFileIds")
    expires_in: int | None = Field(default=None, alias="expiresIn")


class CreateBundleResponse(BaseModel):
    """Response from creating bundle"""
    model_config = ConfigDict(populate_by_name=True)

    bundle: DownloadBundle


class ListBundlesRequest(BaseModel):
    """Request to list bundles"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    status: BundleStatus | None = None
    search: str | None = None
    limit: int | None = None
    offset: int | None = None


class ListBundlesResponse(BaseModel):
    """Response from listing bundles"""
    model_config = ConfigDict(populate_by_name=True)

    bundles: list[DownloadBundle]
    total: int
    has_more: bool = Field(alias="hasMore")


class BundleDownloadUrlRequest(BaseModel):
    """Request to get bundle download URL"""
    model_config = ConfigDict(populate_by_name=True)

    bundle_id: str = Field(alias="bundleId")
    expires_in: int | None = Field(default=None, alias="expiresIn")


class BundleDownloadUrlResponse(BaseModel):
    """Bundle download URL response"""
    model_config = ConfigDict(populate_by_name=True)

    download_url: str = Field(alias="downloadUrl")
    expires_at: datetime = Field(alias="expiresAt")


# Usage types
CdnEnvironment = Literal["sandbox", "production"]


class CdnUsageRequest(BaseModel):
    """Request for CDN usage"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: CdnEnvironment | None = None
    period_start: datetime | str | None = Field(default=None, alias="periodStart")
    period_end: datetime | str | None = Field(default=None, alias="periodEnd")


class CdnUsageResponse(BaseModel):
    """CDN usage response"""
    model_config = ConfigDict(populate_by_name=True)

    period_start: datetime = Field(alias="periodStart")
    period_end: datetime = Field(alias="periodEnd")
    requests: int
    bandwidth_bytes: int = Field(alias="bandwidthBytes")
    bandwidth_formatted: str = Field(alias="bandwidthFormatted")
    transformations: int
    storage_bytes: int = Field(alias="storageBytes")
    storage_formatted: str = Field(alias="storageFormatted")
    estimated_cost_cents: int = Field(alias="estimatedCostCents")
    estimated_cost_formatted: str = Field(alias="estimatedCostFormatted")


class CdnUsageHistoryRequest(BaseModel):
    """Request for CDN usage history"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: CdnEnvironment | None = None
    days: int | None = None
    granularity: Literal["hour", "day", "week", "month"] | None = None


class CdnUsageDataPoint(BaseModel):
    """CDN usage data point"""
    model_config = ConfigDict(populate_by_name=True)

    timestamp: datetime
    requests: int
    bandwidth_bytes: int = Field(alias="bandwidthBytes")
    transformations: int


class CdnUsageHistoryTotals(BaseModel):
    """CDN usage history totals"""
    model_config = ConfigDict(populate_by_name=True)

    requests: int
    bandwidth_bytes: int = Field(alias="bandwidthBytes")
    transformations: int


class CdnUsageHistoryResponse(BaseModel):
    """CDN usage history response"""
    model_config = ConfigDict(populate_by_name=True)

    data: list[CdnUsageDataPoint]
    totals: CdnUsageHistoryTotals


class CdnStorageBreakdownRequest(BaseModel):
    """Request for storage breakdown"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: CdnEnvironment | None = None
    group_by: Literal["type", "folder"] | None = Field(default=None, alias="groupBy")


class CdnStorageBreakdownItem(BaseModel):
    """Storage breakdown item"""
    model_config = ConfigDict(populate_by_name=True)

    key: str
    count: int
    size_bytes: int = Field(alias="sizeBytes")
    size_formatted: str = Field(alias="sizeFormatted")
    percentage: float


class CdnStorageBreakdownTotal(BaseModel):
    """Storage breakdown total"""
    model_config = ConfigDict(populate_by_name=True)

    count: int
    size_bytes: int = Field(alias="sizeBytes")
    size_formatted: str = Field(alias="sizeFormatted")


class CdnStorageBreakdownResponse(BaseModel):
    """Storage breakdown response"""
    model_config = ConfigDict(populate_by_name=True)

    items: list[CdnStorageBreakdownItem]
    total: CdnStorageBreakdownTotal


# Video thumbnail types
class VideoThumbnail(BaseModel):
    """Video thumbnail"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    asset_id: str = Field(alias="assetId")
    timestamp: float
    url: str
    width: int | None = None
    height: int | None = None
    format: str


class ListThumbnailsResponse(BaseModel):
    """Response from listing thumbnails"""
    model_config = ConfigDict(populate_by_name=True)

    thumbnails: list[VideoThumbnail]


# Video merge types
MergeStatus = TranscodingStatus
MergeQuality = VideoQuality
MergeOutputFormat = Literal["mp4", "webm"]
# "auto" matches the orientation of the first visual input; explicit values
# force the canvas, with the quality preset setting the short edge
MergeAspectRatio = Literal["auto", "16:9", "9:16", "1:1"]


class TextOverlayShadow(BaseModel):
    """Text overlay shadow configuration"""
    model_config = ConfigDict(populate_by_name=True)

    color: str | None = None
    offset_x: int | None = Field(default=None, alias="offsetX")
    offset_y: int | None = Field(default=None, alias="offsetY")


class TextOverlayStroke(BaseModel):
    """Text overlay stroke configuration"""
    model_config = ConfigDict(populate_by_name=True)

    color: str | None = None
    width: int | None = None


class TextOverlay(BaseModel):
    """Text overlay configuration"""
    model_config = ConfigDict(populate_by_name=True)

    text: str
    position: Literal["top", "center", "bottom"] | None = None
    font_size: int | None = Field(default=None, alias="fontSize")
    font_family: str | None = Field(default=None, alias="fontFamily")
    font_weight: Literal["normal", "bold"] | None = Field(default=None, alias="fontWeight")
    color: str | None = None
    background_color: str | None = Field(default=None, alias="backgroundColor")
    padding: int | None = None
    max_width: int | None = Field(default=None, alias="maxWidth")
    shadow: TextOverlayShadow | None = None
    stroke: TextOverlayStroke | None = None


class MergeInputItem(BaseModel):
    """Merge input item"""
    model_config = ConfigDict(populate_by_name=True)

    asset_id: str = Field(alias="assetId")
    duration: float | None = None
    start_time: float | None = Field(default=None, alias="startTime")
    end_time: float | None = Field(default=None, alias="endTime")
    text_overlay: TextOverlay | None = Field(default=None, alias="textOverlay")


class AudioTrackInput(BaseModel):
    """Audio track input"""
    model_config = ConfigDict(populate_by_name=True)

    asset_id: str = Field(alias="assetId")
    loop: bool | None = None
    fade_in: float | None = Field(default=None, alias="fadeIn")
    fade_out: float | None = Field(default=None, alias="fadeOut")


class MergeOutputConfig(BaseModel):
    """Merge output configuration"""
    model_config = ConfigDict(populate_by_name=True)

    format: MergeOutputFormat | None = None
    quality: MergeQuality | None = None
    aspect_ratio: MergeAspectRatio | None = Field(default=None, alias="aspectRatio")
    filename: str | None = None


class CreateMergeJobRequest(BaseModel):
    """Request to create merge job"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    inputs: list[MergeInputItem]
    audio_track: AudioTrackInput | None = Field(default=None, alias="audioTrack")
    output: MergeOutputConfig | None = None
    webhook_url: str | None = Field(default=None, alias="webhookUrl")


class MergeJob(BaseModel):
    """Merge job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: Literal["sandbox", "production"]
    inputs: list[MergeInputItem]
    audio_track_asset_id: str | None = Field(default=None, alias="audioTrackAssetId")
    output_format: MergeOutputFormat = Field(alias="outputFormat")
    output_quality: MergeQuality = Field(alias="outputQuality")
    output_aspect_ratio: MergeAspectRatio = Field(default="auto", alias="outputAspectRatio")
    output_filename: str | None = Field(default=None, alias="outputFilename")
    output_asset_id: str | None = Field(default=None, alias="outputAssetId")
    status: MergeStatus
    progress: int | None = None
    error_message: str | None = Field(default=None, alias="errorMessage")
    started_at: datetime | None = Field(default=None, alias="startedAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")
    total_duration_seconds: float | None = Field(default=None, alias="totalDurationSeconds")
    webhook_url: str | None = Field(default=None, alias="webhookUrl")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")


class MergeOutputAsset(BaseModel):
    """Merge output asset details"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    cdn_url: str = Field(alias="cdnUrl")
    direct_url: str = Field(alias="directUrl")
    filename: str
    size: int
    duration: float | None = None


class MergeJobWithOutput(MergeJob):
    """Merge job with output asset details"""
    model_config = ConfigDict(populate_by_name=True)

    output_asset: MergeOutputAsset | None = Field(default=None, alias="outputAsset")


class ListMergeJobsRequest(BaseModel):
    """Request to list merge jobs"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    status: MergeStatus | None = None
    limit: int | None = None
    offset: int | None = None


class ListMergeJobsResponse(BaseModel):
    """Response from listing merge jobs"""
    model_config = ConfigDict(populate_by_name=True)

    jobs: list[MergeJob]
    total: int
    has_more: bool = Field(alias="hasMore")


# S3 Import types
ImportJobStatus = Literal["pending", "validating", "importing", "completed", "failed", "cancelled"]
ImportAuthType = Literal["iam_credentials", "role_assumption"]
ImportPathMode = Literal["preserve", "flatten"]
ImportFileStatus = Literal["pending", "importing", "completed", "failed", "skipped"]


class ImportError(BaseModel):
    """Import error"""
    model_config = ConfigDict(populate_by_name=True)

    key: str
    error: str
    timestamp: str


class CreateImportRequest(BaseModel):
    """Request to create S3 import job"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: CdnEnvironment | None = None
    source_bucket: str = Field(alias="sourceBucket")
    source_region: str = Field(alias="sourceRegion")
    source_prefix: str | None = Field(default=None, alias="sourcePrefix")
    auth_type: ImportAuthType = Field(alias="authType")
    access_key_id: str | None = Field(default=None, alias="accessKeyId")
    secret_access_key: str | None = Field(default=None, alias="secretAccessKey")
    role_arn: str | None = Field(default=None, alias="roleArn")
    external_id: str | None = Field(default=None, alias="externalId")
    path_mode: ImportPathMode | None = Field(default=None, alias="pathMode")
    target_folder: str | None = Field(default=None, alias="targetFolder")
    notify_email: str | None = Field(default=None, alias="notifyEmail")


class CreateImportResponse(BaseModel):
    """Response from creating import job"""
    model_config = ConfigDict(populate_by_name=True)

    import_id: str = Field(alias="importId")
    status: ImportJobStatus
    source_bucket: str = Field(alias="sourceBucket")
    source_region: str = Field(alias="sourceRegion")
    source_prefix: str | None = Field(default=None, alias="sourcePrefix")
    created_at: datetime = Field(alias="createdAt")


class ImportJob(BaseModel):
    """Import job"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str = Field(alias="projectId")
    environment: CdnEnvironment
    source_bucket: str = Field(alias="sourceBucket")
    source_region: str = Field(alias="sourceRegion")
    source_prefix: str | None = Field(default=None, alias="sourcePrefix")
    auth_type: ImportAuthType = Field(alias="authType")
    path_mode: ImportPathMode = Field(alias="pathMode")
    target_folder: str | None = Field(default=None, alias="targetFolder")
    status: ImportJobStatus
    total_files: int = Field(alias="totalFiles")
    processed_files: int = Field(alias="processedFiles")
    skipped_files: int = Field(alias="skippedFiles")
    failed_files: int = Field(alias="failedFiles")
    total_bytes: int = Field(alias="totalBytes")
    processed_bytes: int = Field(alias="processedBytes")
    errors: list[ImportError] | None = None
    notify_email: str | None = Field(default=None, alias="notifyEmail")
    started_at: datetime | None = Field(default=None, alias="startedAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")


class ListImportsRequest(BaseModel):
    """Request to list import jobs"""
    model_config = ConfigDict(populate_by_name=True)

    project_slug: str = Field(alias="projectSlug")
    environment: CdnEnvironment | None = None
    status: ImportJobStatus | None = None
    sort_by: Literal["createdAt", "status", "totalFiles"] | None = Field(default=None, alias="sortBy")
    sort_order: Literal["asc", "desc"] | None = Field(default=None, alias="sortOrder")
    limit: int | None = None
    offset: int | None = None


class ImportJobSummary(BaseModel):
    """Import job summary"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    source_bucket: str = Field(alias="sourceBucket")
    source_region: str = Field(alias="sourceRegion")
    source_prefix: str | None = Field(default=None, alias="sourcePrefix")
    status: ImportJobStatus
    total_files: int = Field(alias="totalFiles")
    processed_files: int = Field(alias="processedFiles")
    skipped_files: int = Field(alias="skippedFiles")
    failed_files: int = Field(alias="failedFiles")
    total_bytes: int = Field(alias="totalBytes")
    processed_bytes: int = Field(alias="processedBytes")
    started_at: datetime | None = Field(default=None, alias="startedAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")
    created_at: datetime = Field(alias="createdAt")


class ListImportsResponse(BaseModel):
    """Response from listing import jobs"""
    model_config = ConfigDict(populate_by_name=True)

    imports: list[ImportJobSummary]
    total: int
    has_more: bool = Field(alias="hasMore")


class CancelImportResponse(BaseModel):
    """Response from cancelling import"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    status: ImportJobStatus


class RetryImportResponse(BaseModel):
    """Response from retrying import"""
    model_config = ConfigDict(populate_by_name=True)

    success: bool
    retried_count: int = Field(alias="retriedCount")
    status: ImportJobStatus


class ListImportFilesRequest(BaseModel):
    """Request to list import files"""
    model_config = ConfigDict(populate_by_name=True)

    import_id: str = Field(alias="importId")
    status: ImportFileStatus | None = None
    sort_by: Literal["createdAt", "sourceKey", "sourceSize", "status"] | None = Field(default=None, alias="sortBy")
    sort_order: Literal["asc", "desc"] | None = Field(default=None, alias="sortOrder")
    limit: int | None = None
    offset: int | None = None


class ImportFile(BaseModel):
    """Import file"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    import_job_id: str = Field(alias="importJobId")
    source_key: str = Field(alias="sourceKey")
    source_size: int = Field(alias="sourceSize")
    source_mime_type: str | None = Field(default=None, alias="sourceMimeType")
    source_etag: str | None = Field(default=None, alias="sourceEtag")
    asset_id: str | None = Field(default=None, alias="assetId")
    status: ImportFileStatus
    error_message: str | None = Field(default=None, alias="errorMessage")
    retry_count: int = Field(alias="retryCount")
    last_attempt_at: datetime | None = Field(default=None, alias="lastAttemptAt")
    created_at: datetime = Field(alias="createdAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")


class ListImportFilesResponse(BaseModel):
    """Response from listing import files"""
    model_config = ConfigDict(populate_by_name=True)

    files: list[ImportFile]
    total: int
    has_more: bool = Field(alias="hasMore")
