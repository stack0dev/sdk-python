"""
Tests for the CDN module
"""

from __future__ import annotations

import pytest

from stack0.cdn import CDN, AsyncCDN
from stack0.cdn.types import (
    CreateBundleRequest,
    CreateFolderRequest,
    CreateImportRequest,
    CreateMergeJobRequest,
    GenerateGifRequest,
    GetFolderTreeRequest,
    ListAssetsRequest,
    ListBundlesRequest,
    ListFoldersRequest,
    ListImportsRequest,
    ListJobsRequest,
    ListMergeJobsRequest,
    ListPrivateFilesRequest,
    MergeInputItem,
    MoveAssetsRequest,
    MoveFolderRequest,
    PrivateDownloadUrlRequest,
    PrivateUploadUrlRequest,
    ThumbnailRequest,
    TranscodeVideoRequest,
    TransformOptions,
    UpdateAssetRequest,
    UpdateFolderRequest,
    UpdatePrivateFileRequest,
    UploadUrlRequest,
    VideoVariant,
)
from tests.conftest import MockAsyncHTTPClient, MockHTTPClient


class TestCDNUpload:
    """Tests for CDN upload operations"""

    def test_get_upload_url(self) -> None:
        """Test generating an upload URL"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/upload": {
                "uploadUrl": "https://s3.example.com/upload?signed=true",
                "assetId": "asset_123",
                "cdnUrl": "https://cdn.stack0.dev/asset_123.png",
                "expiresAt": "2024-01-15T11:00:00Z",
            }
        })
        cdn = CDN(mock_http, cdn_url="https://cdn.stack0.dev")  # type: ignore

        response = cdn.get_upload_url(UploadUrlRequest(
            project_slug="my-project",
            filename="test.png",
            mime_type="image/png",
            size=1024,
        ))

        assert response.upload_url == "https://s3.example.com/upload?signed=true"
        assert response.asset_id == "asset_123"
        body = mock_http.requests[0]["body"]
        assert body["projectSlug"] == "my-project"
        assert body["filename"] == "test.png"
        assert body["mimeType"] == "image/png"
        assert body["size"] == 1024

    def test_confirm_upload(self) -> None:
        """Test confirming an upload"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/upload/asset_123/confirm": {
                "id": "asset_123",
                "filename": "test.png",
                "originalFilename": "test.png",
                "mimeType": "image/png",
                "size": 1024,
                "type": "image",
                "s3Key": "assets/test.png",
                "cdnUrl": "https://cdn.stack0.dev/assets/test.png",
                "status": "ready",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        asset = cdn.confirm_upload("asset_123")

        assert asset.id == "asset_123"
        assert asset.status == "ready"


class TestCDNAssets:
    """Tests for CDN asset operations"""

    def test_get_asset(self) -> None:
        """Test getting an asset by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/assets/asset_123": {
                "id": "asset_123",
                "filename": "test.png",
                "originalFilename": "test.png",
                "mimeType": "image/png",
                "size": 1024,
                "type": "image",
                "s3Key": "assets/test.png",
                "cdnUrl": "https://cdn.stack0.dev/assets/test.png",
                "width": 800,
                "height": 600,
                "status": "ready",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        asset = cdn.get("asset_123")

        assert asset.id == "asset_123"
        assert asset.width == 800
        assert asset.height == 600

    def test_update_asset(self) -> None:
        """Test updating an asset"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/cdn/assets/asset_123": {
                "id": "asset_123",
                "filename": "renamed.png",
                "originalFilename": "test.png",
                "mimeType": "image/png",
                "size": 1024,
                "type": "image",
                "s3Key": "assets/test.png",
                "cdnUrl": "https://cdn.stack0.dev/assets/test.png",
                "status": "ready",
                "tags": ["important"],
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        asset = cdn.update(UpdateAssetRequest(
            id="asset_123",
            filename="renamed.png",
            tags=["important"],
        ))

        assert asset.filename == "renamed.png"
        assert asset.tags == ["important"]

    def test_delete_asset(self) -> None:
        """Test deleting an asset"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/cdn/assets/asset_123": {"success": True}
        })
        cdn = CDN(mock_http)  # type: ignore

        result = cdn.delete("asset_123")

        assert result["success"] is True

    def test_delete_many_assets(self) -> None:
        """Test deleting multiple assets"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/assets/delete": {
                "success": True,
                "deletedCount": 3,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.delete_many(["asset_1", "asset_2", "asset_3"])

        assert response.success is True
        assert response.deleted_count == 3

    def test_list_assets(self) -> None:
        """Test listing assets"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/assets?projectSlug=my-project&type=image&limit=10": {
                "assets": [
                    {
                        "id": "asset_1",
                        "filename": "test1.png",
                        "originalFilename": "test1.png",
                        "mimeType": "image/png",
                        "size": 1024,
                        "type": "image",
                        "s3Key": "assets/test1.png",
                        "cdnUrl": "https://cdn.stack0.dev/assets/test1.png",
                        "status": "ready",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list(ListAssetsRequest(
            project_slug="my-project",
            type="image",
            limit=10,
        ))

        assert len(response.assets) == 1
        assert response.assets[0].id == "asset_1"
        assert response.total == 1

    def test_move_assets(self) -> None:
        """Test moving assets to a folder"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/assets/move": {
                "success": True,
                "movedCount": 2,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.move(MoveAssetsRequest(
            asset_ids=["asset_1", "asset_2"],
            folder="images",
        ))

        assert response.success is True
        assert response.moved_count == 2


class TestCDNTransformations:
    """Tests for CDN image transformations"""

    def test_get_transform_url_with_full_url(self) -> None:
        """Test getting transform URL with full URL input"""
        mock_http = MockHTTPClient()
        cdn = CDN(mock_http, cdn_url="https://cdn.stack0.dev")  # type: ignore

        url = cdn.get_transform_url(
            "https://cdn.stack0.dev/assets/test.png",
            TransformOptions(
                width=400,
                format="webp",
                quality=80,
            ),
        )

        assert "f=webp" in url
        assert "q=80" in url
        assert "w=" in url  # Width is rounded to nearest allowed width

    def test_get_transform_url_with_s3_key(self) -> None:
        """Test getting transform URL with S3 key"""
        mock_http = MockHTTPClient()
        cdn = CDN(mock_http, cdn_url="https://cdn.stack0.dev")  # type: ignore

        url = cdn.get_transform_url(
            "assets/test.png",
            TransformOptions(
                width=800,
                height=600,
                fit="cover",
            ),
        )

        assert url.startswith("https://cdn.stack0.dev/assets/test.png")
        assert "fit=cover" in url
        assert "h=600" in url

    def test_get_transform_url_without_cdn_url_raises(self) -> None:
        """Test that S3 key without cdn_url raises ValueError"""
        mock_http = MockHTTPClient()
        cdn = CDN(mock_http)  # type: ignore

        with pytest.raises(ValueError, match="cdn_url"):
            cdn.get_transform_url(
                "assets/test.png",
                TransformOptions(width=400),
            )

    def test_get_transform_url_with_all_options(self) -> None:
        """Test transform URL with all available options"""
        mock_http = MockHTTPClient()
        cdn = CDN(mock_http, cdn_url="https://cdn.stack0.dev")  # type: ignore

        url = cdn.get_transform_url(
            "https://cdn.stack0.dev/test.png",
            TransformOptions(
                width=800,
                height=600,
                format="webp",
                quality=85,
                fit="cover",
                crop="center",
                blur=2.5,
                sharpen=1.5,
                brightness=10,
                saturation=20,
                grayscale=True,
                rotate=90,
                flip=True,
                flop=True,
            ),
        )

        assert "blur=2.5" in url
        assert "sharpen=1.5" in url
        assert "brightness=10" in url
        assert "grayscale=true" in url
        assert "rotate=90" in url
        assert "flip=y" in url
        assert "flop=x" in url


class TestCDNFolders:
    """Tests for CDN folder operations"""

    def test_create_folder(self) -> None:
        """Test creating a folder"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/folders": {
                "id": "folder_123",
                "name": "images",
                "path": "/images",
                "assetCount": 0,
                "totalSize": 0,
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        folder = cdn.create_folder(CreateFolderRequest(
            project_slug="my-project",
            name="images",
        ))

        assert folder.id == "folder_123"
        assert folder.name == "images"
        assert folder.path == "/images"

    def test_get_folder(self) -> None:
        """Test getting a folder by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/folders/folder_123": {
                "id": "folder_123",
                "name": "images",
                "path": "/images",
                "assetCount": 5,
                "totalSize": 10240,
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        folder = cdn.get_folder("folder_123")

        assert folder.id == "folder_123"
        assert folder.asset_count == 5

    def test_get_folder_tree(self) -> None:
        """Test getting the folder tree"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/folders/tree?projectSlug=my-project": {
                "tree": [
                    {
                        "id": "folder_1",
                        "name": "images",
                        "path": "/images",
                        "assetCount": 5,
                        "children": [
                            {
                                "id": "folder_2",
                                "name": "thumbnails",
                                "path": "/images/thumbnails",
                                "assetCount": 10,
                                "children": [],
                            },
                        ],
                    },
                ],
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        tree = cdn.get_folder_tree(GetFolderTreeRequest(
            project_slug="my-project",
        ))

        assert len(tree) == 1
        assert tree[0].name == "images"
        assert len(tree[0].children) == 1
        assert tree[0].children[0].name == "thumbnails"

    def test_update_folder(self) -> None:
        """Test updating a folder"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/cdn/folders/folder_123": {
                "id": "folder_123",
                "name": "photos",
                "path": "/photos",
                "assetCount": 5,
                "totalSize": 10240,
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        folder = cdn.update_folder(UpdateFolderRequest(
            id="folder_123",
            name="photos",
        ))

        assert folder.name == "photos"

    def test_delete_folder(self) -> None:
        """Test deleting a folder"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/cdn/folders/folder_123": {"success": True}
        })
        cdn = CDN(mock_http)  # type: ignore

        result = cdn.delete_folder("folder_123")

        assert result["success"] is True

    def test_list_folders(self) -> None:
        """Test listing folders"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/folders": {
                "folders": [
                    {
                        "id": "folder_1",
                        "name": "images",
                        "path": "/images",
                        "assetCount": 5,
                        "totalSize": 10240,
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list_folders()

        assert len(response.folders) == 1
        assert response.folders[0].name == "images"

    def test_move_folder(self) -> None:
        """Test moving a folder"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/folders/move": {"success": True}
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.move_folder(MoveFolderRequest(
            id="folder_123",
            new_parent_id="folder_456",
        ))

        assert response.success is True


class TestCDNVideoTranscoding:
    """Tests for CDN video transcoding operations"""

    def test_transcode_video(self) -> None:
        """Test starting a video transcoding job"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/video/transcode": {
                "id": "job_123",
                "assetId": "asset_123",
                "status": "pending",
                "outputFormat": "hls",
                "variants": [{"quality": "720p"}],
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        job = cdn.transcode(TranscodeVideoRequest(
            project_slug="my-project",
            asset_id="asset_123",
            output_format="hls",
            variants=[VideoVariant(quality="720p")],
        ))

        assert job.id == "job_123"
        assert job.status == "pending"
        assert job.output_format == "hls"

    def test_get_job(self) -> None:
        """Test getting a transcoding job"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/jobs/job_123": {
                "id": "job_123",
                "assetId": "asset_123",
                "status": "completed",
                "outputFormat": "hls",
                "variants": [{"quality": "720p"}],
                "progress": 100,
                "createdAt": "2024-01-15T10:00:00Z",
                "completedAt": "2024-01-15T10:05:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        job = cdn.get_job("job_123")

        assert job.id == "job_123"
        assert job.status == "completed"
        assert job.progress == 100

    def test_list_jobs(self) -> None:
        """Test listing transcoding jobs"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/jobs?projectSlug=my-project&status=completed": {
                "jobs": [
                    {
                        "id": "job_1",
                        "assetId": "asset_1",
                        "status": "completed",
                        "outputFormat": "hls",
                        "variants": [{"quality": "720p"}],
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list_jobs(ListJobsRequest(
            project_slug="my-project",
            status="completed",
        ))

        assert len(response.jobs) == 1
        assert response.jobs[0].status == "completed"

    def test_cancel_job(self) -> None:
        """Test cancelling a transcoding job"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/video/jobs/job_123/cancel": {"success": True}
        })
        cdn = CDN(mock_http)  # type: ignore

        result = cdn.cancel_job("job_123")

        assert result["success"] is True

    def test_get_streaming_urls(self) -> None:
        """Test getting streaming URLs"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/stream/asset_123": {
                "hlsUrl": "https://cdn.stack0.dev/hls/asset_123/playlist.m3u8",
                "mp4Urls": [
                    {"quality": "720p", "url": "https://cdn.stack0.dev/mp4/asset_123_720p.mp4"},
                ],
                "thumbnails": [
                    {"url": "https://cdn.stack0.dev/thumb/asset_123.jpg", "timestamp": 5.0, "width": 320, "height": 180},
                ],
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        urls = cdn.get_streaming_urls("asset_123")

        assert urls.hls_url == "https://cdn.stack0.dev/hls/asset_123/playlist.m3u8"
        assert len(urls.mp4_urls) == 1
        assert urls.mp4_urls[0].quality == "720p"

    def test_get_thumbnail(self) -> None:
        """Test getting a video thumbnail"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/thumbnail/asset_123?timestamp=5.0&width=320": {
                "url": "https://cdn.stack0.dev/thumb/asset_123_5s.jpg",
                "timestamp": 5.0,
                "width": 320,
                "height": 180,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        thumbnail = cdn.get_thumbnail(ThumbnailRequest(
            asset_id="asset_123",
            timestamp=5.0,
            width=320,
        ))

        assert thumbnail.timestamp == 5.0
        assert thumbnail.width == 320


class TestCDNGif:
    """Tests for CDN GIF generation"""

    def test_generate_gif(self) -> None:
        """Test generating a GIF from video"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/video/gif": {
                "id": "gif_123",
                "assetId": "asset_123",
                "startTime": 0.0,
                "duration": 5.0,
                "fps": 15,
                "status": "pending",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        gif = cdn.generate_gif(GenerateGifRequest(
            project_slug="my-project",
            asset_id="asset_123",
            start_time=0.0,
            duration=5.0,
            fps=15,
        ))

        assert gif.id == "gif_123"
        assert gif.status == "pending"
        assert gif.duration == 5.0

    def test_get_gif(self) -> None:
        """Test getting a GIF by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/gif/gif_123": {
                "id": "gif_123",
                "assetId": "asset_123",
                "startTime": 0.0,
                "duration": 5.0,
                "fps": 15,
                "url": "https://cdn.stack0.dev/gif/gif_123.gif",
                "width": 320,
                "height": 180,
                "status": "completed",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        gif = cdn.get_gif("gif_123")

        assert gif is not None
        assert gif.status == "completed"
        assert gif.url == "https://cdn.stack0.dev/gif/gif_123.gif"


class TestCDNPrivateFiles:
    """Tests for CDN private file operations"""

    def test_get_private_upload_url(self) -> None:
        """Test getting private upload URL"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/private/upload": {
                "uploadUrl": "https://s3.example.com/private-upload?signed=true",
                "fileId": "file_123",
                "expiresAt": "2024-01-15T11:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.get_private_upload_url(PrivateUploadUrlRequest(
            project_slug="my-project",
            filename="secret.pdf",
            mime_type="application/pdf",
            size=2048,
        ))

        assert response.file_id == "file_123"
        assert "signed=true" in response.upload_url

    def test_get_private_download_url(self) -> None:
        """Test getting private download URL"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/private/file_123/download": {
                "downloadUrl": "https://s3.example.com/private-download?signed=true",
                "expiresAt": "2024-01-15T11:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.get_private_download_url(PrivateDownloadUrlRequest(
            file_id="file_123",
            expires_in=3600,
        ))

        assert "signed=true" in response.download_url

    def test_list_private_files(self) -> None:
        """Test listing private files"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/private?projectSlug=my-project&limit=10": {
                "files": [
                    {
                        "id": "file_1",
                        "filename": "secret.pdf",
                        "originalFilename": "secret.pdf",
                        "mimeType": "application/pdf",
                        "size": 2048,
                        "s3Key": "private/secret.pdf",
                        "status": "ready",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list_private_files(ListPrivateFilesRequest(
            project_slug="my-project",
            limit=10,
        ))

        assert len(response.files) == 1
        assert response.files[0].filename == "secret.pdf"

    def test_update_private_file(self) -> None:
        """Test updating a private file"""
        mock_http = MockHTTPClient(responses={
            "PATCH:/cdn/private/file_123": {
                "id": "file_123",
                "filename": "secret.pdf",
                "originalFilename": "secret.pdf",
                "mimeType": "application/pdf",
                "size": 2048,
                "s3Key": "private/secret.pdf",
                "description": "Important document",
                "status": "ready",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        file = cdn.update_private_file(UpdatePrivateFileRequest(
            file_id="file_123",
            description="Important document",
        ))

        assert file.description == "Important document"


class TestCDNBundles:
    """Tests for CDN bundle operations"""

    def test_create_bundle(self) -> None:
        """Test creating a download bundle"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/bundles": {
                "bundle": {
                    "id": "bundle_123",
                    "name": "My Assets",
                    "status": "pending",
                    "assetIds": ["asset_1", "asset_2"],
                    "createdAt": "2024-01-15T10:00:00Z",
                },
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.create_bundle(CreateBundleRequest(
            project_slug="my-project",
            name="My Assets",
            asset_ids=["asset_1", "asset_2"],
        ))

        assert response.bundle.id == "bundle_123"
        assert response.bundle.status == "pending"

    def test_get_bundle(self) -> None:
        """Test getting a bundle"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/bundles/bundle_123": {
                "id": "bundle_123",
                "name": "My Assets",
                "status": "ready",
                "assetIds": ["asset_1", "asset_2"],
                "size": 10240,
                "fileCount": 2,
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        bundle = cdn.get_bundle("bundle_123")

        assert bundle.id == "bundle_123"
        assert bundle.status == "ready"
        assert bundle.file_count == 2

    def test_list_bundles(self) -> None:
        """Test listing bundles"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/bundles?projectSlug=my-project": {
                "bundles": [
                    {
                        "id": "bundle_1",
                        "name": "Bundle 1",
                        "status": "ready",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list_bundles(ListBundlesRequest(
            project_slug="my-project",
        ))

        assert len(response.bundles) == 1


class TestCDNUsage:
    """Tests for CDN usage operations"""

    def test_get_usage(self) -> None:
        """Test getting usage stats"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/usage": {
                "periodStart": "2024-01-01T00:00:00Z",
                "periodEnd": "2024-01-31T23:59:59Z",
                "requests": 10000,
                "bandwidthBytes": 1073741824,
                "bandwidthFormatted": "1 GB",
                "transformations": 500,
                "storageBytes": 536870912,
                "storageFormatted": "512 MB",
                "estimatedCostCents": 250,
                "estimatedCostFormatted": "$2.50",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        usage = cdn.get_usage()

        assert usage.requests == 10000
        assert usage.bandwidth_formatted == "1 GB"
        assert usage.estimated_cost_cents == 250


class TestCDNMergeJobs:
    """Tests for CDN video merge operations"""

    def test_create_merge_job(self) -> None:
        """Test creating a merge job"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/video/merge": {
                "id": "merge_123",
                "organizationId": "org_1",
                "projectId": "proj_1",
                "environment": "production",
                "inputs": [{"assetId": "asset_1"}, {"assetId": "asset_2"}],
                "outputFormat": "mp4",
                "outputQuality": "1080p",
                "status": "pending",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        job = cdn.create_merge_job(CreateMergeJobRequest(
            project_slug="my-project",
            inputs=[
                MergeInputItem(asset_id="asset_1"),
                MergeInputItem(asset_id="asset_2"),
            ],
        ))

        assert job.id == "merge_123"
        assert job.status == "pending"

    def test_get_merge_job(self) -> None:
        """Test getting a merge job"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/merge/merge_123": {
                "id": "merge_123",
                "organizationId": "org_1",
                "projectId": "proj_1",
                "environment": "production",
                "inputs": [{"assetId": "asset_1"}],
                "outputFormat": "mp4",
                "outputQuality": "1080p",
                "status": "completed",
                "outputAsset": {
                    "id": "asset_merged",
                    "cdnUrl": "https://cdn.stack0.dev/merged.mp4",
                    "directUrl": "https://s3.example.com/merged.mp4",
                    "filename": "merged.mp4",
                    "size": 10485760,
                    "duration": 120.0,
                },
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        job = cdn.get_merge_job("merge_123")

        assert job.id == "merge_123"
        assert job.status == "completed"
        assert job.output_asset is not None
        assert job.output_asset.duration == 120.0

    def test_list_merge_jobs(self) -> None:
        """Test listing merge jobs"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/video/merge?projectSlug=my-project": {
                "jobs": [
                    {
                        "id": "merge_1",
                        "organizationId": "org_1",
                        "projectId": "proj_1",
                        "environment": "production",
                        "inputs": [{"assetId": "asset_1"}],
                        "outputFormat": "mp4",
                        "outputQuality": "1080p",
                        "status": "completed",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list_merge_jobs(ListMergeJobsRequest(
            project_slug="my-project",
        ))

        assert len(response.jobs) == 1


class TestCDNImports:
    """Tests for CDN S3 import operations"""

    def test_create_import(self) -> None:
        """Test creating an import job"""
        mock_http = MockHTTPClient(responses={
            "POST:/cdn/imports": {
                "importId": "import_123",
                "status": "pending",
                "sourceBucket": "my-bucket",
                "sourceRegion": "us-east-1",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.create_import(CreateImportRequest(
            project_slug="my-project",
            source_bucket="my-bucket",
            source_region="us-east-1",
            auth_type="iam_credentials",
            access_key_id="AKIAIOSFODNN7EXAMPLE",
            secret_access_key="wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
        ))

        assert response.import_id == "import_123"
        assert response.status == "pending"

    def test_get_import(self) -> None:
        """Test getting an import job"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/imports/import_123": {
                "id": "import_123",
                "organizationId": "org_1",
                "projectId": "proj_1",
                "environment": "production",
                "sourceBucket": "my-bucket",
                "sourceRegion": "us-east-1",
                "authType": "iam_credentials",
                "pathMode": "preserve",
                "status": "completed",
                "totalFiles": 100,
                "processedFiles": 100,
                "skippedFiles": 0,
                "failedFiles": 0,
                "totalBytes": 104857600,
                "processedBytes": 104857600,
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        job = cdn.get_import("import_123")

        assert job is not None
        assert job.status == "completed"
        assert job.total_files == 100
        assert job.processed_files == 100

    def test_list_imports(self) -> None:
        """Test listing import jobs"""
        mock_http = MockHTTPClient(responses={
            "GET:/cdn/imports?projectSlug=my-project": {
                "imports": [
                    {
                        "id": "import_1",
                        "sourceBucket": "my-bucket",
                        "sourceRegion": "us-east-1",
                        "status": "completed",
                        "totalFiles": 50,
                        "processedFiles": 50,
                        "skippedFiles": 0,
                        "failedFiles": 0,
                        "totalBytes": 52428800,
                        "processedBytes": 52428800,
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = CDN(mock_http)  # type: ignore

        response = cdn.list_imports(ListImportsRequest(
            project_slug="my-project",
        ))

        assert len(response.imports) == 1


class TestAsyncCDN:
    """Tests for async CDN client"""

    @pytest.mark.asyncio
    async def test_get_upload_url(self) -> None:
        """Test async upload URL generation"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/cdn/upload": {
                "uploadUrl": "https://s3.example.com/upload?signed=true",
                "assetId": "asset_123",
                "cdnUrl": "https://cdn.stack0.dev/asset_123.png",
                "expiresAt": "2024-01-15T11:00:00Z",
            }
        })
        cdn = AsyncCDN(mock_http)  # type: ignore

        response = await cdn.get_upload_url(UploadUrlRequest(
            project_slug="my-project",
            filename="test.png",
            mime_type="image/png",
            size=1024,
        ))

        assert response.asset_id == "asset_123"

    @pytest.mark.asyncio
    async def test_get_asset(self) -> None:
        """Test async get asset"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/cdn/assets/asset_123": {
                "id": "asset_123",
                "filename": "test.png",
                "originalFilename": "test.png",
                "mimeType": "image/png",
                "size": 1024,
                "type": "image",
                "s3Key": "assets/test.png",
                "cdnUrl": "https://cdn.stack0.dev/assets/test.png",
                "status": "ready",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = AsyncCDN(mock_http)  # type: ignore

        asset = await cdn.get("asset_123")

        assert asset.id == "asset_123"

    @pytest.mark.asyncio
    async def test_list_assets(self) -> None:
        """Test async list assets"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/cdn/assets?projectSlug=my-project": {
                "assets": [
                    {
                        "id": "asset_1",
                        "filename": "test.png",
                        "originalFilename": "test.png",
                        "mimeType": "image/png",
                        "size": 1024,
                        "type": "image",
                        "s3Key": "assets/test.png",
                        "cdnUrl": "https://cdn.stack0.dev/assets/test.png",
                        "status": "ready",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                ],
                "total": 1,
                "hasMore": False,
            }
        })
        cdn = AsyncCDN(mock_http)  # type: ignore

        response = await cdn.list(ListAssetsRequest(project_slug="my-project"))

        assert len(response.assets) == 1

    @pytest.mark.asyncio
    async def test_transcode(self) -> None:
        """Test async video transcoding"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/cdn/video/transcode": {
                "id": "job_123",
                "assetId": "asset_123",
                "status": "pending",
                "outputFormat": "hls",
                "variants": [{"quality": "720p"}],
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        cdn = AsyncCDN(mock_http)  # type: ignore

        job = await cdn.transcode(TranscodeVideoRequest(
            project_slug="my-project",
            asset_id="asset_123",
            output_format="hls",
            variants=[VideoVariant(quality="720p")],
        ))

        assert job.id == "job_123"
        assert job.status == "pending"
