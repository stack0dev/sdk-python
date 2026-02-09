"""
Templates client for Stack0 Mail API
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .types import (
    CreateTemplateRequest,
    DeleteTemplateResponse,
    ListTemplatesRequest,
    ListTemplatesResponse,
    PreviewTemplateRequest,
    PreviewTemplateResponse,
    Template,
    UpdateTemplateRequest,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Templates:
    """Synchronous templates client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(self, request: ListTemplatesRequest | None = None) -> ListTemplatesResponse:
        """List all templates"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.is_active is not None:
                params.append(f"isActive={str(request.is_active).lower()}")
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/mail/templates{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListTemplatesResponse.model_validate(data)

    def get(self, id: str) -> Template:
        """Get a template by ID"""
        data = self._http.get(f"/mail/templates/{id}")
        return Template.model_validate(data)

    def get_by_slug(self, slug: str) -> Template:
        """Get a template by slug"""
        data = self._http.get(f"/mail/templates/slug/{slug}")
        return Template.model_validate(data)

    def create(self, request: CreateTemplateRequest) -> Template:
        """Create a new template"""
        data = self._http.post("/mail/templates", request.model_dump(by_alias=True, exclude_none=True))
        return Template.model_validate(data)

    def update(self, request: UpdateTemplateRequest) -> Template:
        """Update a template"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = self._http.put(f"/mail/templates/{request.id}", body)
        return Template.model_validate(data)

    def delete(self, id: str) -> DeleteTemplateResponse:
        """Delete a template"""
        data = self._http.delete(f"/mail/templates/{id}")
        return DeleteTemplateResponse.model_validate(data)

    def preview(self, request: PreviewTemplateRequest) -> PreviewTemplateResponse:
        """Preview a template with variables"""
        data = self._http.post(f"/mail/templates/{request.id}/preview", {"variables": request.variables})
        return PreviewTemplateResponse.model_validate(data)


class AsyncTemplates:
    """Asynchronous templates client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, request: ListTemplatesRequest | None = None) -> ListTemplatesResponse:
        """List all templates"""
        params: list[str] = []
        if request:
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.is_active is not None:
                params.append(f"isActive={str(request.is_active).lower()}")
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/mail/templates{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListTemplatesResponse.model_validate(data)

    async def get(self, id: str) -> Template:
        """Get a template by ID"""
        data = await self._http.get(f"/mail/templates/{id}")
        return Template.model_validate(data)

    async def get_by_slug(self, slug: str) -> Template:
        """Get a template by slug"""
        data = await self._http.get(f"/mail/templates/slug/{slug}")
        return Template.model_validate(data)

    async def create(self, request: CreateTemplateRequest) -> Template:
        """Create a new template"""
        data = await self._http.post("/mail/templates", request.model_dump(by_alias=True, exclude_none=True))
        return Template.model_validate(data)

    async def update(self, request: UpdateTemplateRequest) -> Template:
        """Update a template"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"id"})
        data = await self._http.put(f"/mail/templates/{request.id}", body)
        return Template.model_validate(data)

    async def delete(self, id: str) -> DeleteTemplateResponse:
        """Delete a template"""
        data = await self._http.delete(f"/mail/templates/{id}")
        return DeleteTemplateResponse.model_validate(data)

    async def preview(self, request: PreviewTemplateRequest) -> PreviewTemplateResponse:
        """Preview a template with variables"""
        data = await self._http.post(f"/mail/templates/{request.id}/preview", {"variables": request.variables})
        return PreviewTemplateResponse.model_validate(data)
