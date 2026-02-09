"""
Stack0 CDN Client
Upload, manage, and transform assets
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING, Any

from .types import (
    Asset,
    BundleDownloadUrlRequest,
    BundleDownloadUrlResponse,
    CancelImportResponse,
    CdnStorageBreakdownRequest,
    CdnStorageBreakdownResponse,
    CdnUsageHistoryRequest,
    CdnUsageHistoryResponse,
    CdnUsageRequest,
    CdnUsageResponse,
    CreateBundleRequest,
    CreateBundleResponse,
    CreateFolderRequest,
    CreateImportRequest,
    CreateImportResponse,
    CreateMergeJobRequest,
    DeleteAssetsResponse,
    DownloadBundle,
    ExtractAudioRequest,
    ExtractAudioResponse,
    Folder,
    FolderTreeNode,
    GenerateGifRequest,
    GetFolderTreeRequest,
    ImageWatermarkConfig,
    ImportFile,
    ImportJob,
    ListAssetsRequest,
    ListAssetsResponse,
    ListBundlesRequest,
    ListBundlesResponse,
    ListFoldersRequest,
    ListFoldersResponse,
    ListGifsRequest,
    ListImportFilesRequest,
    ListImportFilesResponse,
    ListImportsRequest,
    ListImportsResponse,
    ListJobsRequest,
    ListJobsResponse,
    ListMergeJobsRequest,
    ListMergeJobsResponse,
    ListPrivateFilesRequest,
    ListPrivateFilesResponse,
    ListThumbnailsResponse,
    MergeJob,
    MergeJobWithOutput,
    MoveAssetsRequest,
    MoveAssetsResponse,
    MoveFolderRequest,
    MoveFolderResponse,
    MovePrivateFilesRequest,
    MovePrivateFilesResponse,
    PrivateDownloadUrlRequest,
    PrivateDownloadUrlResponse,
    PrivateFile,
    PrivateUploadUrlRequest,
    PrivateUploadUrlResponse,
    RegenerateThumbnailRequest,
    RegenerateThumbnailResponse,
    RetryImportResponse,
    StreamingUrls,
    ThumbnailRequest,
    ThumbnailResponse,
    TranscodeJob,
    TranscodeVideoRequest,
    TransformOptions,
    UpdateAssetRequest,
    UpdateFolderRequest,
    UpdatePrivateFileRequest,
    UploadUrlRequest,
    UploadUrlResponse,
    VideoGif,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


ALLOWED_WIDTHS = [256, 384, 640, 750, 828, 1080, 1200, 1920, 2048, 3840]


class CDN:
    """Synchronous CDN client"""

    def __init__(self, http: HTTPClient, cdn_url: str | None = None) -> None:
        self._http = http
        self._cdn_url = cdn_url

    def _get_nearest_width(self, width: int) -> int:
        """Find the nearest allowed width for optimal caching"""
        return min(ALLOWED_WIDTHS, key=lambda w: abs(w - width))

    def get_upload_url(self, request: UploadUrlRequest) -> UploadUrlResponse:
        """Generate a presigned URL for uploading a file"""
        data = self._http.post("/cdn/upload", request.model_dump(by_alias=True, exclude_none=True))
        return UploadUrlResponse.model_validate(data)

    def confirm_upload(self, asset_id: str) -> Asset:
        """Confirm that an upload has completed"""
        data = self._http.post(f"/cdn/upload/{asset_id}/confirm", {})
        return Asset.model_validate(data)

    def upload(
        self,
        project_slug: str,
        file: bytes,
        filename: str,
        mime_type: str,
        folder: str | None = None,
        metadata: dict[str, Any] | None = None,
        watermark: ImageWatermarkConfig | None = None,
    ) -> Asset:
        """Upload a file directly (handles presigned URL flow automatically)"""
        import httpx

        size = len(file)

        request = UploadUrlRequest(
            project_slug=project_slug,
            filename=filename,
            mime_type=mime_type,
            size=size,
            folder=folder,
            metadata=metadata,
            watermark=watermark,
        )
        upload_response = self.get_upload_url(request)

        response = httpx.put(
            upload_response.upload_url,
            content=file,
            headers={"Content-Type": mime_type},
        )
        response.raise_for_status()

        return self.confirm_upload(upload_response.asset_id)

    def get(self, id: str) -> Asset:
        """Get an asset by ID"""
        data = self._http.get(f"/cdn/assets/{id}")
        return Asset.model_validate(data)

    def update(self, request: UpdateAssetRequest) -> Asset:
        """Update asset metadata"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.patch(f"/cdn/assets/{request.id}", body)
        return Asset.model_validate(data)

    def delete(self, id: str) -> dict[str, bool]:
        """Delete an asset"""
        data = self._http.delete_with_body(f"/cdn/assets/{id}", {"id": id})
        return data

    def delete_many(self, ids: list[str]) -> DeleteAssetsResponse:
        """Delete multiple assets"""
        data = self._http.post("/cdn/assets/delete", {"ids": ids})
        return DeleteAssetsResponse.model_validate(data)

    def list(self, request: ListAssetsRequest) -> ListAssetsResponse:
        """List assets with filters and pagination"""
        params: list[str] = [f"projectSlug={request.project_slug}"]
        if request.folder is not None:
            params.append(f"folder={request.folder or ''}")
        if request.type:
            params.append(f"type={request.type}")
        if request.status:
            params.append(f"status={request.status}")
        if request.search:
            params.append(f"search={request.search}")
        if request.tags:
            params.append(f"tags={','.join(request.tags)}")
        if request.sort_by:
            params.append(f"sortBy={request.sort_by}")
        if request.sort_order:
            params.append(f"sortOrder={request.sort_order}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = self._http.get(f"/cdn/assets?{query}")
        return ListAssetsResponse.model_validate(data)

    def move(self, request: MoveAssetsRequest) -> MoveAssetsResponse:
        """Move assets to a different folder"""
        data = self._http.post("/cdn/assets/move", request.model_dump(by_alias=True, exclude_none=True))
        return MoveAssetsResponse.model_validate(data)

    def get_transform_url(self, asset_url_or_s3_key: str, options: TransformOptions) -> str:
        """Get a transformed image URL (client-side, no API call)"""
        if asset_url_or_s3_key.startswith("http://") or asset_url_or_s3_key.startswith("https://"):
            from urllib.parse import urlparse
            parsed = urlparse(asset_url_or_s3_key)
            base_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
        elif self._cdn_url:
            cdn_base = self._cdn_url.rstrip("/")
            base_url = f"{cdn_base}/{asset_url_or_s3_key}"
        else:
            raise ValueError("get_transform_url requires either a full URL or cdn_url to be configured")

        params: list[str] = []
        if options.format:
            params.append(f"f={options.format}")
        if options.quality is not None:
            params.append(f"q={options.quality}")
        if options.width is not None:
            width = self._get_nearest_width(options.width)
            params.append(f"w={width}")
        if options.height is not None:
            params.append(f"h={options.height}")
        if options.fit:
            params.append(f"fit={options.fit}")
        if options.crop:
            params.append(f"crop={options.crop}")
        if options.crop_x is not None:
            params.append(f"crop-x={options.crop_x}")
        if options.crop_y is not None:
            params.append(f"crop-y={options.crop_y}")
        if options.crop_width is not None:
            params.append(f"crop-w={options.crop_width}")
        if options.crop_height is not None:
            params.append(f"crop-h={options.crop_height}")
        if options.blur is not None:
            params.append(f"blur={options.blur}")
        if options.sharpen is not None:
            params.append(f"sharpen={options.sharpen}")
        if options.brightness is not None:
            params.append(f"brightness={options.brightness}")
        if options.saturation is not None:
            params.append(f"saturation={options.saturation}")
        if options.grayscale:
            params.append("grayscale=true")
        if options.rotate is not None:
            params.append(f"rotate={options.rotate}")
        if options.flip:
            params.append("flip=y")
        if options.flop:
            params.append("flop=x")

        if not params:
            return base_url
        return f"{base_url}?{'&'.join(params)}"

    # Folder methods
    def get_folder_tree(self, request: GetFolderTreeRequest) -> list[FolderTreeNode]:
        """Get folder tree for navigation"""
        params = [f"projectSlug={request.project_slug}"]
        if request.max_depth:
            params.append(f"maxDepth={request.max_depth}")
        data = self._http.get(f"/cdn/folders/tree?{'&'.join(params)}")
        return [FolderTreeNode.model_validate(node) for node in data.get("tree", [])]

    def create_folder(self, request: CreateFolderRequest) -> Folder:
        """Create a new folder"""
        data = self._http.post("/cdn/folders", request.model_dump(by_alias=True, exclude_none=True))
        return Folder.model_validate(data)

    def delete_folder(self, id: str, delete_contents: bool = False) -> dict[str, bool]:
        """Delete a folder"""
        params = f"?deleteContents=true" if delete_contents else ""
        data = self._http.delete_with_body(f"/cdn/folders/{id}{params}", {"id": id, "deleteContents": delete_contents})
        return data

    def get_folder(self, id: str) -> Folder:
        """Get a folder by ID"""
        data = self._http.get(f"/cdn/folders/{id}")
        return Folder.model_validate(data)

    def get_folder_by_path(self, path: str) -> Folder:
        """Get a folder by its path"""
        from urllib.parse import quote
        encoded_path = quote(path, safe="")
        data = self._http.get(f"/cdn/folders/path/{encoded_path}")
        return Folder.model_validate(data)

    def update_folder(self, request: UpdateFolderRequest) -> Folder:
        """Update a folder's name"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.patch(f"/cdn/folders/{request.id}", body)
        return Folder.model_validate(data)

    def list_folders(self, request: ListFoldersRequest | None = None) -> ListFoldersResponse:
        """List folders with optional filters"""
        params: list[str] = []
        if request:
            if request.parent_id is not None:
                params.append(f"parentId={request.parent_id or ''}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/cdn/folders{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListFoldersResponse.model_validate(data)

    def move_folder(self, request: MoveFolderRequest) -> MoveFolderResponse:
        """Move a folder to a new parent"""
        data = self._http.post("/cdn/folders/move", request.model_dump(by_alias=True, exclude_none=True))
        return MoveFolderResponse.model_validate(data)

    # Video transcoding methods
    def transcode(self, request: TranscodeVideoRequest) -> TranscodeJob:
        """Start a video transcoding job"""
        data = self._http.post("/cdn/video/transcode", request.model_dump(by_alias=True, exclude_none=True))
        return TranscodeJob.model_validate(data)

    def get_job(self, job_id: str) -> TranscodeJob:
        """Get a transcoding job by ID"""
        data = self._http.get(f"/cdn/video/jobs/{job_id}")
        return TranscodeJob.model_validate(data)

    def list_jobs(self, request: ListJobsRequest) -> ListJobsResponse:
        """List transcoding jobs with filters"""
        params = [f"projectSlug={request.project_slug}"]
        if request.asset_id:
            params.append(f"assetId={request.asset_id}")
        if request.status:
            params.append(f"status={request.status}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        data = self._http.get(f"/cdn/video/jobs?{'&'.join(params)}")
        return ListJobsResponse.model_validate(data)

    def cancel_job(self, job_id: str) -> dict[str, bool]:
        """Cancel a pending or processing transcoding job"""
        data = self._http.post(f"/cdn/video/jobs/{job_id}/cancel", {})
        return data

    def get_streaming_urls(self, asset_id: str) -> StreamingUrls:
        """Get streaming URLs for a transcoded video"""
        data = self._http.get(f"/cdn/video/stream/{asset_id}")
        return StreamingUrls.model_validate(data)

    def get_thumbnail(self, request: ThumbnailRequest) -> ThumbnailResponse:
        """Generate a thumbnail from a video at a specific timestamp"""
        params = [f"timestamp={request.timestamp}"]
        if request.width:
            params.append(f"width={request.width}")
        if request.format:
            params.append(f"format={request.format}")
        data = self._http.get(f"/cdn/video/thumbnail/{request.asset_id}?{'&'.join(params)}")
        return ThumbnailResponse.model_validate(data)

    def regenerate_thumbnail(self, request: RegenerateThumbnailRequest) -> RegenerateThumbnailResponse:
        """Regenerate a thumbnail for a video"""
        data = self._http.post("/cdn/video/thumbnail/regenerate", request.model_dump(by_alias=True, exclude_none=True))
        return RegenerateThumbnailResponse.model_validate(data)

    def extract_audio(self, request: ExtractAudioRequest) -> ExtractAudioResponse:
        """Extract audio from a video file"""
        data = self._http.post("/cdn/video/extract-audio", request.model_dump(by_alias=True, exclude_none=True))
        return ExtractAudioResponse.model_validate(data)

    def list_thumbnails(self, asset_id: str) -> ListThumbnailsResponse:
        """List all thumbnails for a video asset"""
        data = self._http.get(f"/cdn/video/{asset_id}/thumbnails")
        return ListThumbnailsResponse.model_validate(data)

    # GIF methods
    def generate_gif(self, request: GenerateGifRequest) -> VideoGif:
        """Generate an animated GIF from a video segment"""
        data = self._http.post("/cdn/video/gif", request.model_dump(by_alias=True, exclude_none=True))
        return VideoGif.model_validate(data)

    def get_gif(self, gif_id: str) -> VideoGif | None:
        """Get a specific GIF by ID"""
        data = self._http.get(f"/cdn/video/gif/{gif_id}")
        return VideoGif.model_validate(data) if data else None

    def list_gifs(self, request: ListGifsRequest) -> list[VideoGif]:
        """List all GIFs generated for a video asset"""
        data = self._http.get(f"/cdn/video/{request.asset_id}/gifs")
        return [VideoGif.model_validate(gif) for gif in data]

    # Private files methods
    def get_private_upload_url(self, request: PrivateUploadUrlRequest) -> PrivateUploadUrlResponse:
        """Generate a presigned URL for uploading a private file"""
        data = self._http.post("/cdn/private/upload", request.model_dump(by_alias=True, exclude_none=True))
        return PrivateUploadUrlResponse.model_validate(data)

    def confirm_private_upload(self, file_id: str) -> PrivateFile:
        """Confirm that a private file upload has completed"""
        data = self._http.post(f"/cdn/private/upload/{file_id}/confirm", {})
        return PrivateFile.model_validate(data)

    def upload_private(
        self,
        project_slug: str,
        file: bytes,
        filename: str,
        mime_type: str,
        folder: str | None = None,
        description: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> PrivateFile:
        """Upload a private file directly"""
        import httpx

        size = len(file)

        request = PrivateUploadUrlRequest(
            project_slug=project_slug,
            filename=filename,
            mime_type=mime_type,
            size=size,
            folder=folder,
            description=description,
            metadata=metadata,
        )
        upload_response = self.get_private_upload_url(request)

        response = httpx.put(
            upload_response.upload_url,
            content=file,
            headers={"Content-Type": mime_type},
        )
        response.raise_for_status()

        return self.confirm_private_upload(upload_response.file_id)

    def get_private_download_url(self, request: PrivateDownloadUrlRequest) -> PrivateDownloadUrlResponse:
        """Generate a presigned download URL for a private file"""
        data = self._http.post(f"/cdn/private/{request.file_id}/download", {"expiresIn": request.expires_in})
        return PrivateDownloadUrlResponse.model_validate(data)

    def get_private_file(self, file_id: str) -> PrivateFile:
        """Get a private file by ID"""
        data = self._http.get(f"/cdn/private/{file_id}")
        return PrivateFile.model_validate(data)

    def update_private_file(self, request: UpdatePrivateFileRequest) -> PrivateFile:
        """Update a private file's metadata"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"file_id"})
        data = self._http.patch(f"/cdn/private/{request.file_id}", body)
        return PrivateFile.model_validate(data)

    def delete_private_file(self, file_id: str) -> dict[str, bool]:
        """Delete a private file"""
        data = self._http.delete_with_body(f"/cdn/private/{file_id}", {"fileId": file_id})
        return data

    def delete_private_files(self, file_ids: list[str]) -> dict[str, Any]:
        """Delete multiple private files"""
        data = self._http.post("/cdn/private/delete", {"fileIds": file_ids})
        return data

    def list_private_files(self, request: ListPrivateFilesRequest) -> ListPrivateFilesResponse:
        """List private files with filters and pagination"""
        params = [f"projectSlug={request.project_slug}"]
        if request.folder is not None:
            params.append(f"folder={request.folder or ''}")
        if request.status:
            params.append(f"status={request.status}")
        if request.search:
            params.append(f"search={request.search}")
        if request.sort_by:
            params.append(f"sortBy={request.sort_by}")
        if request.sort_order:
            params.append(f"sortOrder={request.sort_order}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        data = self._http.get(f"/cdn/private?{'&'.join(params)}")
        return ListPrivateFilesResponse.model_validate(data)

    def move_private_files(self, request: MovePrivateFilesRequest) -> MovePrivateFilesResponse:
        """Move private files to a different folder"""
        data = self._http.post("/cdn/private/move", request.model_dump(by_alias=True, exclude_none=True))
        return MovePrivateFilesResponse.model_validate(data)

    # Bundle methods
    def create_bundle(self, request: CreateBundleRequest) -> CreateBundleResponse:
        """Create a download bundle from assets and/or private files"""
        data = self._http.post("/cdn/bundles", request.model_dump(by_alias=True, exclude_none=True))
        return CreateBundleResponse.model_validate(data)

    def get_bundle(self, bundle_id: str) -> DownloadBundle:
        """Get a download bundle by ID"""
        data = self._http.get(f"/cdn/bundles/{bundle_id}")
        return DownloadBundle.model_validate(data)

    def list_bundles(self, request: ListBundlesRequest) -> ListBundlesResponse:
        """List download bundles with filters and pagination"""
        params = [f"projectSlug={request.project_slug}"]
        if request.status:
            params.append(f"status={request.status}")
        if request.search:
            params.append(f"search={request.search}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        data = self._http.get(f"/cdn/bundles?{'&'.join(params)}")
        return ListBundlesResponse.model_validate(data)

    def get_bundle_download_url(self, request: BundleDownloadUrlRequest) -> BundleDownloadUrlResponse:
        """Generate a presigned download URL for a bundle"""
        data = self._http.post(f"/cdn/bundles/{request.bundle_id}/download", {"expiresIn": request.expires_in})
        return BundleDownloadUrlResponse.model_validate(data)

    def delete_bundle(self, bundle_id: str) -> dict[str, bool]:
        """Delete a download bundle"""
        data = self._http.delete_with_body(f"/cdn/bundles/{bundle_id}", {"bundleId": bundle_id})
        return data

    # Usage methods
    def get_usage(self, request: CdnUsageRequest | None = None) -> CdnUsageResponse:
        """Get current usage stats for the billing period"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.period_start:
                date_str = request.period_start.isoformat() if isinstance(request.period_start, datetime) else request.period_start
                params.append(f"periodStart={date_str}")
            if request.period_end:
                date_str = request.period_end.isoformat() if isinstance(request.period_end, datetime) else request.period_end
                params.append(f"periodEnd={date_str}")

        query = "&".join(params)
        path = f"/cdn/usage{'?' + query if query else ''}"
        data = self._http.get(path)
        return CdnUsageResponse.model_validate(data)

    def get_usage_history(self, request: CdnUsageHistoryRequest | None = None) -> CdnUsageHistoryResponse:
        """Get usage history (time series data for charts)"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.days:
                params.append(f"days={request.days}")
            if request.granularity:
                params.append(f"granularity={request.granularity}")

        query = "&".join(params)
        path = f"/cdn/usage/history{'?' + query if query else ''}"
        data = self._http.get(path)
        return CdnUsageHistoryResponse.model_validate(data)

    def get_storage_breakdown(self, request: CdnStorageBreakdownRequest | None = None) -> CdnStorageBreakdownResponse:
        """Get storage breakdown by type or folder"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.group_by:
                params.append(f"groupBy={request.group_by}")

        query = "&".join(params)
        path = f"/cdn/usage/storage-breakdown{'?' + query if query else ''}"
        data = self._http.get(path)
        return CdnStorageBreakdownResponse.model_validate(data)

    # Video merge methods
    def create_merge_job(self, request: CreateMergeJobRequest) -> MergeJob:
        """Create a merge job to combine multiple videos/images"""
        data = self._http.post("/cdn/video/merge", request.model_dump(by_alias=True, exclude_none=True))
        return MergeJob.model_validate(data)

    def get_merge_job(self, job_id: str) -> MergeJobWithOutput:
        """Get a merge job by ID with output asset details"""
        data = self._http.get(f"/cdn/video/merge/{job_id}")
        return MergeJobWithOutput.model_validate(data)

    def list_merge_jobs(self, request: ListMergeJobsRequest) -> ListMergeJobsResponse:
        """List merge jobs with optional filters"""
        params = [f"projectSlug={request.project_slug}"]
        if request.status:
            params.append(f"status={request.status}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        data = self._http.get(f"/cdn/video/merge?{'&'.join(params)}")
        return ListMergeJobsResponse.model_validate(data)

    def cancel_merge_job(self, job_id: str) -> dict[str, bool]:
        """Cancel a pending or processing merge job"""
        data = self._http.post(f"/cdn/video/merge/{job_id}/cancel", {})
        return data

    # S3 Import methods
    def create_import(self, request: CreateImportRequest) -> CreateImportResponse:
        """Create an S3 import job to bulk import files"""
        data = self._http.post("/cdn/imports", request.model_dump(by_alias=True, exclude_none=True))
        return CreateImportResponse.model_validate(data)

    def get_import(self, import_id: str) -> ImportJob | None:
        """Get an import job by ID"""
        data = self._http.get(f"/cdn/imports/{import_id}")
        return ImportJob.model_validate(data) if data else None

    def list_imports(self, request: ListImportsRequest) -> ListImportsResponse:
        """List import jobs with pagination and filters"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")
        if request.status:
            params.append(f"status={request.status}")
        if request.sort_by:
            params.append(f"sortBy={request.sort_by}")
        if request.sort_order:
            params.append(f"sortOrder={request.sort_order}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        data = self._http.get(f"/cdn/imports?{'&'.join(params)}")
        return ListImportsResponse.model_validate(data)

    def cancel_import(self, import_id: str) -> CancelImportResponse:
        """Cancel a running import job"""
        data = self._http.post(f"/cdn/imports/{import_id}/cancel", {})
        return CancelImportResponse.model_validate(data)

    def retry_import(self, import_id: str) -> RetryImportResponse:
        """Retry failed files in an import job"""
        data = self._http.post(f"/cdn/imports/{import_id}/retry", {})
        return RetryImportResponse.model_validate(data)

    def list_import_files(self, request: ListImportFilesRequest) -> ListImportFilesResponse:
        """List files in an import job"""
        params: list[str] = []
        if request.status:
            params.append(f"status={request.status}")
        if request.sort_by:
            params.append(f"sortBy={request.sort_by}")
        if request.sort_order:
            params.append(f"sortOrder={request.sort_order}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        path = f"/cdn/imports/{request.import_id}/files{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListImportFilesResponse.model_validate(data)


class AsyncCDN:
    """Asynchronous CDN client"""

    def __init__(self, http: AsyncHTTPClient, cdn_url: str | None = None) -> None:
        self._http = http
        self._cdn_url = cdn_url

    def _get_nearest_width(self, width: int) -> int:
        """Find the nearest allowed width for optimal caching"""
        return min(ALLOWED_WIDTHS, key=lambda w: abs(w - width))

    async def get_upload_url(self, request: UploadUrlRequest) -> UploadUrlResponse:
        """Generate a presigned URL for uploading a file"""
        data = await self._http.post("/cdn/upload", request.model_dump(by_alias=True, exclude_none=True))
        return UploadUrlResponse.model_validate(data)

    async def confirm_upload(self, asset_id: str) -> Asset:
        """Confirm that an upload has completed"""
        data = await self._http.post(f"/cdn/upload/{asset_id}/confirm", {})
        return Asset.model_validate(data)

    async def upload(
        self,
        project_slug: str,
        file: bytes,
        filename: str,
        mime_type: str,
        folder: str | None = None,
        metadata: dict[str, Any] | None = None,
        watermark: ImageWatermarkConfig | None = None,
    ) -> Asset:
        """Upload a file directly (handles presigned URL flow automatically)"""
        import httpx

        size = len(file)

        request = UploadUrlRequest(
            project_slug=project_slug,
            filename=filename,
            mime_type=mime_type,
            size=size,
            folder=folder,
            metadata=metadata,
            watermark=watermark,
        )
        upload_response = await self.get_upload_url(request)

        async with httpx.AsyncClient() as client:
            response = await client.put(
                upload_response.upload_url,
                content=file,
                headers={"Content-Type": mime_type},
            )
            response.raise_for_status()

        return await self.confirm_upload(upload_response.asset_id)

    async def get(self, id: str) -> Asset:
        """Get an asset by ID"""
        data = await self._http.get(f"/cdn/assets/{id}")
        return Asset.model_validate(data)

    async def update(self, request: UpdateAssetRequest) -> Asset:
        """Update asset metadata"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = await self._http.patch(f"/cdn/assets/{request.id}", body)
        return Asset.model_validate(data)

    async def delete(self, id: str) -> dict[str, bool]:
        """Delete an asset"""
        data = await self._http.delete_with_body(f"/cdn/assets/{id}", {"id": id})
        return data

    async def delete_many(self, ids: list[str]) -> DeleteAssetsResponse:
        """Delete multiple assets"""
        data = await self._http.post("/cdn/assets/delete", {"ids": ids})
        return DeleteAssetsResponse.model_validate(data)

    async def list(self, request: ListAssetsRequest) -> ListAssetsResponse:
        """List assets with filters and pagination"""
        params: list[str] = [f"projectSlug={request.project_slug}"]
        if request.folder is not None:
            params.append(f"folder={request.folder or ''}")
        if request.type:
            params.append(f"type={request.type}")
        if request.status:
            params.append(f"status={request.status}")
        if request.search:
            params.append(f"search={request.search}")
        if request.tags:
            params.append(f"tags={','.join(request.tags)}")
        if request.sort_by:
            params.append(f"sortBy={request.sort_by}")
        if request.sort_order:
            params.append(f"sortOrder={request.sort_order}")
        if request.limit:
            params.append(f"limit={request.limit}")
        if request.offset:
            params.append(f"offset={request.offset}")

        query = "&".join(params)
        data = await self._http.get(f"/cdn/assets?{query}")
        return ListAssetsResponse.model_validate(data)

    async def move(self, request: MoveAssetsRequest) -> MoveAssetsResponse:
        """Move assets to a different folder"""
        data = await self._http.post("/cdn/assets/move", request.model_dump(by_alias=True, exclude_none=True))
        return MoveAssetsResponse.model_validate(data)

    def get_transform_url(self, asset_url_or_s3_key: str, options: TransformOptions) -> str:
        """Get a transformed image URL (client-side, no API call)"""
        if asset_url_or_s3_key.startswith("http://") or asset_url_or_s3_key.startswith("https://"):
            from urllib.parse import urlparse
            parsed = urlparse(asset_url_or_s3_key)
            base_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
        elif self._cdn_url:
            cdn_base = self._cdn_url.rstrip("/")
            base_url = f"{cdn_base}/{asset_url_or_s3_key}"
        else:
            raise ValueError("get_transform_url requires either a full URL or cdn_url to be configured")

        params: list[str] = []
        if options.format:
            params.append(f"f={options.format}")
        if options.quality is not None:
            params.append(f"q={options.quality}")
        if options.width is not None:
            width = self._get_nearest_width(options.width)
            params.append(f"w={width}")
        if options.height is not None:
            params.append(f"h={options.height}")
        if options.fit:
            params.append(f"fit={options.fit}")
        if options.crop:
            params.append(f"crop={options.crop}")
        if options.crop_x is not None:
            params.append(f"crop-x={options.crop_x}")
        if options.crop_y is not None:
            params.append(f"crop-y={options.crop_y}")
        if options.crop_width is not None:
            params.append(f"crop-w={options.crop_width}")
        if options.crop_height is not None:
            params.append(f"crop-h={options.crop_height}")
        if options.blur is not None:
            params.append(f"blur={options.blur}")
        if options.sharpen is not None:
            params.append(f"sharpen={options.sharpen}")
        if options.brightness is not None:
            params.append(f"brightness={options.brightness}")
        if options.saturation is not None:
            params.append(f"saturation={options.saturation}")
        if options.grayscale:
            params.append("grayscale=true")
        if options.rotate is not None:
            params.append(f"rotate={options.rotate}")
        if options.flip:
            params.append("flip=y")
        if options.flop:
            params.append("flop=x")

        if not params:
            return base_url
        return f"{base_url}?{'&'.join(params)}"

    # Additional async methods follow the same pattern as sync methods
    # For brevity, implementing the most commonly used ones

    async def get_folder_tree(self, request: GetFolderTreeRequest) -> list[FolderTreeNode]:
        """Get folder tree for navigation"""
        params = [f"projectSlug={request.project_slug}"]
        if request.max_depth:
            params.append(f"maxDepth={request.max_depth}")
        data = await self._http.get(f"/cdn/folders/tree?{'&'.join(params)}")
        return [FolderTreeNode.model_validate(node) for node in data.get("tree", [])]

    async def create_folder(self, request: CreateFolderRequest) -> Folder:
        """Create a new folder"""
        data = await self._http.post("/cdn/folders", request.model_dump(by_alias=True, exclude_none=True))
        return Folder.model_validate(data)

    async def transcode(self, request: TranscodeVideoRequest) -> TranscodeJob:
        """Start a video transcoding job"""
        data = await self._http.post("/cdn/video/transcode", request.model_dump(by_alias=True, exclude_none=True))
        return TranscodeJob.model_validate(data)

    async def get_job(self, job_id: str) -> TranscodeJob:
        """Get a transcoding job by ID"""
        data = await self._http.get(f"/cdn/video/jobs/{job_id}")
        return TranscodeJob.model_validate(data)

    async def get_streaming_urls(self, asset_id: str) -> StreamingUrls:
        """Get streaming URLs for a transcoded video"""
        data = await self._http.get(f"/cdn/video/stream/{asset_id}")
        return StreamingUrls.model_validate(data)

    async def generate_gif(self, request: GenerateGifRequest) -> VideoGif:
        """Generate an animated GIF from a video segment"""
        data = await self._http.post("/cdn/video/gif", request.model_dump(by_alias=True, exclude_none=True))
        return VideoGif.model_validate(data)

    async def get_gif(self, gif_id: str) -> VideoGif | None:
        """Get a specific GIF by ID"""
        data = await self._http.get(f"/cdn/video/gif/{gif_id}")
        return VideoGif.model_validate(data) if data else None

    async def get_usage(self, request: CdnUsageRequest | None = None) -> CdnUsageResponse:
        """Get current usage stats for the billing period"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.period_start:
                date_str = request.period_start.isoformat() if isinstance(request.period_start, datetime) else request.period_start
                params.append(f"periodStart={date_str}")
            if request.period_end:
                date_str = request.period_end.isoformat() if isinstance(request.period_end, datetime) else request.period_end
                params.append(f"periodEnd={date_str}")

        query = "&".join(params)
        path = f"/cdn/usage{'?' + query if query else ''}"
        data = await self._http.get(path)
        return CdnUsageResponse.model_validate(data)

    async def create_merge_job(self, request: CreateMergeJobRequest) -> MergeJob:
        """Create a merge job to combine multiple videos/images"""
        data = await self._http.post("/cdn/video/merge", request.model_dump(by_alias=True, exclude_none=True))
        return MergeJob.model_validate(data)

    async def get_merge_job(self, job_id: str) -> MergeJobWithOutput:
        """Get a merge job by ID with output asset details"""
        data = await self._http.get(f"/cdn/video/merge/{job_id}")
        return MergeJobWithOutput.model_validate(data)

    async def create_import(self, request: CreateImportRequest) -> CreateImportResponse:
        """Create an S3 import job to bulk import files"""
        data = await self._http.post("/cdn/imports", request.model_dump(by_alias=True, exclude_none=True))
        return CreateImportResponse.model_validate(data)

    async def get_import(self, import_id: str) -> ImportJob | None:
        """Get an import job by ID"""
        data = await self._http.get(f"/cdn/imports/{import_id}")
        return ImportJob.model_validate(data) if data else None
