"""
Domains client for Stack0 Mail API
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from .types import (
    AddDomainRequest,
    AddDomainResponse,
    DeleteDomainResponse,
    Domain,
    GetDnsRecordsResponse,
    ListDomainsRequest,
    VerifyDomainResponse,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Domains:
    """Synchronous domains client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(self, request: ListDomainsRequest) -> list[Domain]:
        """List all domains for the organization"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        data = self._http.get(f"/mail/domains?{query}")
        return [Domain.model_validate(d) for d in data]

    def add(self, request: AddDomainRequest) -> AddDomainResponse:
        """Add a new domain"""
        data = self._http.post("/mail/domains", request.model_dump(by_alias=True, exclude_none=True))
        return AddDomainResponse.model_validate(data)

    def get_dns_records(self, domain_id: str) -> GetDnsRecordsResponse:
        """Get DNS records for a domain"""
        data = self._http.get(f"/mail/domains/{domain_id}/dns")
        return GetDnsRecordsResponse.model_validate(data)

    def verify(self, domain_id: str) -> VerifyDomainResponse:
        """Verify a domain"""
        data = self._http.post(f"/mail/domains/{domain_id}/verify", {})
        return VerifyDomainResponse.model_validate(data)

    def delete(self, domain_id: str) -> DeleteDomainResponse:
        """Delete a domain"""
        data = self._http.delete(f"/mail/domains/{domain_id}")
        return DeleteDomainResponse.model_validate(data)

    def set_default(self, domain_id: str) -> Domain:
        """Set a domain as the default"""
        data = self._http.post(f"/mail/domains/{domain_id}/default", {})
        return Domain.model_validate(data)


class AsyncDomains:
    """Asynchronous domains client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, request: ListDomainsRequest) -> list[Domain]:
        """List all domains for the organization"""
        params = [f"projectSlug={request.project_slug}"]
        if request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        data = await self._http.get(f"/mail/domains?{query}")
        return [Domain.model_validate(d) for d in data]

    async def add(self, request: AddDomainRequest) -> AddDomainResponse:
        """Add a new domain"""
        data = await self._http.post("/mail/domains", request.model_dump(by_alias=True, exclude_none=True))
        return AddDomainResponse.model_validate(data)

    async def get_dns_records(self, domain_id: str) -> GetDnsRecordsResponse:
        """Get DNS records for a domain"""
        data = await self._http.get(f"/mail/domains/{domain_id}/dns")
        return GetDnsRecordsResponse.model_validate(data)

    async def verify(self, domain_id: str) -> VerifyDomainResponse:
        """Verify a domain"""
        data = await self._http.post(f"/mail/domains/{domain_id}/verify", {})
        return VerifyDomainResponse.model_validate(data)

    async def delete(self, domain_id: str) -> DeleteDomainResponse:
        """Delete a domain"""
        data = await self._http.delete(f"/mail/domains/{domain_id}")
        return DeleteDomainResponse.model_validate(data)

    async def set_default(self, domain_id: str) -> Domain:
        """Set a domain as the default"""
        data = await self._http.post(f"/mail/domains/{domain_id}/default", {})
        return Domain.model_validate(data)
