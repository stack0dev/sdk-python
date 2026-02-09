"""
Audiences client for Stack0 Mail API
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .types import (
    AddContactsToAudienceRequest,
    AddContactsToAudienceResponse,
    Audience,
    CreateAudienceRequest,
    DeleteAudienceResponse,
    ListAudienceContactsRequest,
    ListAudienceContactsResponse,
    ListAudiencesRequest,
    ListAudiencesResponse,
    RemoveContactsFromAudienceRequest,
    RemoveContactsFromAudienceResponse,
    UpdateAudienceRequest,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Audiences:
    """Synchronous audiences client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(self, request: ListAudiencesRequest | None = None) -> ListAudiencesResponse:
        """List all audiences"""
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

        query = "&".join(params)
        path = f"/mail/audiences{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListAudiencesResponse.model_validate(data)

    def get(self, id: str) -> Audience:
        """Get an audience by ID"""
        data = self._http.get(f"/mail/audiences/{id}")
        return Audience.model_validate(data)

    def create(self, request: CreateAudienceRequest) -> Audience:
        """Create a new audience"""
        data = self._http.post("/mail/audiences", request.model_dump(by_alias=True, exclude_none=True))
        return Audience.model_validate(data)

    def update(self, request: UpdateAudienceRequest) -> Audience:
        """Update an audience"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.put(f"/mail/audiences/{request.id}", body)
        return Audience.model_validate(data)

    def delete(self, id: str) -> DeleteAudienceResponse:
        """Delete an audience"""
        data = self._http.delete(f"/mail/audiences/{id}")
        return DeleteAudienceResponse.model_validate(data)

    def list_contacts(self, request: ListAudienceContactsRequest) -> ListAudienceContactsResponse:
        """List contacts in an audience"""
        params: list[str] = []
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
        path = f"/mail/audiences/{request.id}/contacts{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListAudienceContactsResponse.model_validate(data)

    def add_contacts(self, request: AddContactsToAudienceRequest) -> AddContactsToAudienceResponse:
        """Add contacts to an audience"""
        data = self._http.post(
            f"/mail/audiences/{request.id}/contacts",
            {"contactIds": request.contact_ids},
        )
        return AddContactsToAudienceResponse.model_validate(data)

    def remove_contacts(self, request: RemoveContactsFromAudienceRequest) -> RemoveContactsFromAudienceResponse:
        """Remove contacts from an audience"""
        data = self._http.delete_with_body(
            f"/mail/audiences/{request.id}/contacts",
            {"contactIds": request.contact_ids},
        )
        return RemoveContactsFromAudienceResponse.model_validate(data)


class AsyncAudiences:
    """Asynchronous audiences client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, request: ListAudiencesRequest | None = None) -> ListAudiencesResponse:
        """List all audiences"""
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

        query = "&".join(params)
        path = f"/mail/audiences{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListAudiencesResponse.model_validate(data)

    async def get(self, id: str) -> Audience:
        """Get an audience by ID"""
        data = await self._http.get(f"/mail/audiences/{id}")
        return Audience.model_validate(data)

    async def create(self, request: CreateAudienceRequest) -> Audience:
        """Create a new audience"""
        data = await self._http.post("/mail/audiences", request.model_dump(by_alias=True, exclude_none=True))
        return Audience.model_validate(data)

    async def update(self, request: UpdateAudienceRequest) -> Audience:
        """Update an audience"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = await self._http.put(f"/mail/audiences/{request.id}", body)
        return Audience.model_validate(data)

    async def delete(self, id: str) -> DeleteAudienceResponse:
        """Delete an audience"""
        data = await self._http.delete(f"/mail/audiences/{id}")
        return DeleteAudienceResponse.model_validate(data)

    async def list_contacts(self, request: ListAudienceContactsRequest) -> ListAudienceContactsResponse:
        """List contacts in an audience"""
        params: list[str] = []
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
        path = f"/mail/audiences/{request.id}/contacts{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListAudienceContactsResponse.model_validate(data)

    async def add_contacts(self, request: AddContactsToAudienceRequest) -> AddContactsToAudienceResponse:
        """Add contacts to an audience"""
        data = await self._http.post(
            f"/mail/audiences/{request.id}/contacts",
            {"contactIds": request.contact_ids},
        )
        return AddContactsToAudienceResponse.model_validate(data)

    async def remove_contacts(self, request: RemoveContactsFromAudienceRequest) -> RemoveContactsFromAudienceResponse:
        """Remove contacts from an audience"""
        data = await self._http.delete_with_body(
            f"/mail/audiences/{request.id}/contacts",
            {"contactIds": request.contact_ids},
        )
        return RemoveContactsFromAudienceResponse.model_validate(data)
