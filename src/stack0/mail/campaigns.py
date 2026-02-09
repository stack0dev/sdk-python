"""
Campaigns client for Stack0 Mail API
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .types import (
    Campaign,
    CampaignStatsResponse,
    CancelCampaignResponse,
    CreateCampaignRequest,
    DeleteCampaignResponse,
    ListCampaignsRequest,
    ListCampaignsResponse,
    PauseCampaignResponse,
    SendCampaignRequest,
    SendCampaignResponse,
    UpdateCampaignRequest,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Campaigns:
    """Synchronous campaigns client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(self, request: ListCampaignsRequest | None = None) -> ListCampaignsResponse:
        """List all campaigns"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.search:
                params.append(f"search={request.search}")
            if request.status:
                params.append(f"status={request.status}")

        query = "&".join(params)
        path = f"/mail/campaigns{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListCampaignsResponse.model_validate(data)

    def get(self, id: str) -> Campaign:
        """Get a campaign by ID"""
        data = self._http.get(f"/mail/campaigns/{id}")
        return Campaign.model_validate(data)

    def create(self, request: CreateCampaignRequest) -> Campaign:
        """Create a new campaign"""
        data = self._http.post("/mail/campaigns", request.model_dump(by_alias=True, exclude_none=True))
        return Campaign.model_validate(data)

    def update(self, request: UpdateCampaignRequest) -> Campaign:
        """Update a campaign"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.put(f"/mail/campaigns/{request.id}", body)
        return Campaign.model_validate(data)

    def delete(self, id: str) -> DeleteCampaignResponse:
        """Delete a campaign"""
        data = self._http.delete(f"/mail/campaigns/{id}")
        return DeleteCampaignResponse.model_validate(data)

    def send(self, request: SendCampaignRequest) -> SendCampaignResponse:
        """Send a campaign"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.post(f"/mail/campaigns/{request.id}/send", body)
        return SendCampaignResponse.model_validate(data)

    def pause(self, id: str) -> PauseCampaignResponse:
        """Pause a sending campaign"""
        data = self._http.post(f"/mail/campaigns/{id}/pause", {})
        return PauseCampaignResponse.model_validate(data)

    def cancel(self, id: str) -> CancelCampaignResponse:
        """Cancel a campaign"""
        data = self._http.post(f"/mail/campaigns/{id}/cancel", {})
        return CancelCampaignResponse.model_validate(data)

    def duplicate(self, id: str) -> Campaign:
        """Duplicate a campaign"""
        data = self._http.post(f"/mail/campaigns/{id}/duplicate", {})
        return Campaign.model_validate(data)

    def get_stats(self, id: str) -> CampaignStatsResponse:
        """Get campaign statistics"""
        data = self._http.get(f"/mail/campaigns/{id}/stats")
        return CampaignStatsResponse.model_validate(data)


class AsyncCampaigns:
    """Asynchronous campaigns client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, request: ListCampaignsRequest | None = None) -> ListCampaignsResponse:
        """List all campaigns"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.search:
                params.append(f"search={request.search}")
            if request.status:
                params.append(f"status={request.status}")

        query = "&".join(params)
        path = f"/mail/campaigns{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListCampaignsResponse.model_validate(data)

    async def get(self, id: str) -> Campaign:
        """Get a campaign by ID"""
        data = await self._http.get(f"/mail/campaigns/{id}")
        return Campaign.model_validate(data)

    async def create(self, request: CreateCampaignRequest) -> Campaign:
        """Create a new campaign"""
        data = await self._http.post("/mail/campaigns", request.model_dump(by_alias=True, exclude_none=True))
        return Campaign.model_validate(data)

    async def update(self, request: UpdateCampaignRequest) -> Campaign:
        """Update a campaign"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = await self._http.put(f"/mail/campaigns/{request.id}", body)
        return Campaign.model_validate(data)

    async def delete(self, id: str) -> DeleteCampaignResponse:
        """Delete a campaign"""
        data = await self._http.delete(f"/mail/campaigns/{id}")
        return DeleteCampaignResponse.model_validate(data)

    async def send(self, request: SendCampaignRequest) -> SendCampaignResponse:
        """Send a campaign"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = await self._http.post(f"/mail/campaigns/{request.id}/send", body)
        return SendCampaignResponse.model_validate(data)

    async def pause(self, id: str) -> PauseCampaignResponse:
        """Pause a sending campaign"""
        data = await self._http.post(f"/mail/campaigns/{id}/pause", {})
        return PauseCampaignResponse.model_validate(data)

    async def cancel(self, id: str) -> CancelCampaignResponse:
        """Cancel a campaign"""
        data = await self._http.post(f"/mail/campaigns/{id}/cancel", {})
        return CancelCampaignResponse.model_validate(data)

    async def duplicate(self, id: str) -> Campaign:
        """Duplicate a campaign"""
        data = await self._http.post(f"/mail/campaigns/{id}/duplicate", {})
        return Campaign.model_validate(data)

    async def get_stats(self, id: str) -> CampaignStatsResponse:
        """Get campaign statistics"""
        data = await self._http.get(f"/mail/campaigns/{id}/stats")
        return CampaignStatsResponse.model_validate(data)
