"""
Contacts client for Stack0 Mail API
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .types import (
    CreateContactRequest,
    DeleteContactResponse,
    ImportContactsRequest,
    ImportContactsResponse,
    ListContactsRequest,
    ListContactsResponse,
    MailContact,
    UpdateContactRequest,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Contacts:
    """Synchronous contacts client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(self, request: ListContactsRequest | None = None) -> ListContactsResponse:
        """List all contacts"""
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
        path = f"/mail/contacts{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListContactsResponse.model_validate(data)

    def get(self, id: str) -> MailContact:
        """Get a contact by ID"""
        data = self._http.get(f"/mail/contacts/{id}")
        return MailContact.model_validate(data)

    def create(self, request: CreateContactRequest) -> MailContact:
        """Create a new contact"""
        data = self._http.post("/mail/contacts", request.model_dump(by_alias=True, exclude_none=True))
        return MailContact.model_validate(data)

    def update(self, request: UpdateContactRequest) -> MailContact:
        """Update a contact"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.put(f"/mail/contacts/{request.id}", body)
        return MailContact.model_validate(data)

    def delete(self, id: str) -> DeleteContactResponse:
        """Delete a contact"""
        data = self._http.delete(f"/mail/contacts/{id}")
        return DeleteContactResponse.model_validate(data)

    def import_contacts(self, request: ImportContactsRequest) -> ImportContactsResponse:
        """Import contacts in bulk"""
        data = self._http.post("/mail/contacts/import", request.model_dump(by_alias=True, exclude_none=True))
        return ImportContactsResponse.model_validate(data)


class AsyncContacts:
    """Asynchronous contacts client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, request: ListContactsRequest | None = None) -> ListContactsResponse:
        """List all contacts"""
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
        path = f"/mail/contacts{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListContactsResponse.model_validate(data)

    async def get(self, id: str) -> MailContact:
        """Get a contact by ID"""
        data = await self._http.get(f"/mail/contacts/{id}")
        return MailContact.model_validate(data)

    async def create(self, request: CreateContactRequest) -> MailContact:
        """Create a new contact"""
        data = await self._http.post("/mail/contacts", request.model_dump(by_alias=True, exclude_none=True))
        return MailContact.model_validate(data)

    async def update(self, request: UpdateContactRequest) -> MailContact:
        """Update a contact"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = await self._http.put(f"/mail/contacts/{request.id}", body)
        return MailContact.model_validate(data)

    async def delete(self, id: str) -> DeleteContactResponse:
        """Delete a contact"""
        data = await self._http.delete(f"/mail/contacts/{id}")
        return DeleteContactResponse.model_validate(data)

    async def import_contacts(self, request: ImportContactsRequest) -> ImportContactsResponse:
        """Import contacts in bulk"""
        data = await self._http.post("/mail/contacts/import", request.model_dump(by_alias=True, exclude_none=True))
        return ImportContactsResponse.model_validate(data)
