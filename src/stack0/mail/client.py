"""
Stack0 Mail Client
Complete email API with support for transactional emails, campaigns, sequences, and more
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from .audiences import AsyncAudiences, Audiences
from .campaigns import AsyncCampaigns, Campaigns
from .contacts import AsyncContacts, Contacts
from .domains import AsyncDomains, Domains
from .events import AsyncEvents, Events
from .sequences import AsyncSequences, Sequences
from .templates import AsyncTemplates, Templates
from .types import (
    CancelEmailResponse,
    EmailAnalyticsResponse,
    GetEmailResponse,
    HourlyAnalyticsResponse,
    ListEmailsRequest,
    ListEmailsResponse,
    ListSendersRequest,
    ListSendersResponse,
    ResendEmailResponse,
    SendBatchEmailRequest,
    SendBatchEmailResponse,
    SendBroadcastEmailRequest,
    SendBroadcastEmailResponse,
    SendEmailRequest,
    SendEmailResponse,
    TimeSeriesAnalyticsRequest,
    TimeSeriesAnalyticsResponse,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Mail:
    """Synchronous mail client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http
        self.domains = Domains(http)
        self.templates = Templates(http)
        self.audiences = Audiences(http)
        self.contacts = Contacts(http)
        self.campaigns = Campaigns(http)
        self.sequences = Sequences(http)
        self.events = Events(http)

    def send(self, request: SendEmailRequest) -> SendEmailResponse:
        """Send a single email"""
        data = self._http.post("/mail/send", request.model_dump(by_alias=True, exclude_none=True))
        return SendEmailResponse.model_validate(data)

    def send_batch(self, request: SendBatchEmailRequest) -> SendBatchEmailResponse:
        """Send multiple emails in a batch (up to 100)"""
        data = self._http.post("/mail/send/batch", request.model_dump(by_alias=True, exclude_none=True))
        return SendBatchEmailResponse.model_validate(data)

    def send_broadcast(self, request: SendBroadcastEmailRequest) -> SendBroadcastEmailResponse:
        """Send a broadcast email (same content to multiple recipients, up to 1000)"""
        data = self._http.post("/mail/send/broadcast", request.model_dump(by_alias=True, exclude_none=True))
        return SendBroadcastEmailResponse.model_validate(data)

    def get(self, id: str) -> GetEmailResponse:
        """Get email details by ID"""
        data = self._http.get(f"/mail/{id}")
        return GetEmailResponse.model_validate(data)

    def list(self, request: ListEmailsRequest | None = None) -> ListEmailsResponse:
        """List emails with optional filters"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.status:
                params.append(f"status={request.status}")
            if request.from_:
                params.append(f"from={request.from_}")
            if request.to:
                params.append(f"to={request.to}")
            if request.subject:
                params.append(f"subject={request.subject}")
            if request.tag:
                params.append(f"tag={request.tag}")
            if request.start_date:
                date_str = request.start_date.isoformat() if isinstance(request.start_date, datetime) else request.start_date
                params.append(f"startDate={date_str}")
            if request.end_date:
                date_str = request.end_date.isoformat() if isinstance(request.end_date, datetime) else request.end_date
                params.append(f"endDate={date_str}")
            if request.sort_by:
                params.append(f"sortBy={request.sort_by}")
            if request.sort_order:
                params.append(f"sortOrder={request.sort_order}")

        query = "&".join(params)
        path = f"/mail{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListEmailsResponse.model_validate(data)

    def resend(self, id: str) -> ResendEmailResponse:
        """Resend a previously sent email"""
        data = self._http.post(f"/mail/{id}/resend", {})
        return ResendEmailResponse.model_validate(data)

    def cancel(self, id: str) -> CancelEmailResponse:
        """Cancel a scheduled email"""
        data = self._http.post(f"/mail/{id}/cancel", {})
        return CancelEmailResponse.model_validate(data)

    def get_analytics(self) -> EmailAnalyticsResponse:
        """Get overall email analytics"""
        data = self._http.get("/mail/analytics")
        return EmailAnalyticsResponse.model_validate(data)

    def get_time_series_analytics(self, request: TimeSeriesAnalyticsRequest | None = None) -> TimeSeriesAnalyticsResponse:
        """Get time series analytics (daily breakdown)"""
        params: list[str] = []
        if request and request.days:
            params.append(f"days={request.days}")

        query = "&".join(params)
        path = f"/mail/analytics/timeseries{'?' + query if query else ''}"
        data = self._http.get(path)
        return TimeSeriesAnalyticsResponse.model_validate(data)

    def get_hourly_analytics(self) -> HourlyAnalyticsResponse:
        """Get hourly analytics"""
        data = self._http.get("/mail/analytics/hourly")
        return HourlyAnalyticsResponse.model_validate(data)

    def list_senders(self, request: ListSendersRequest | None = None) -> ListSendersResponse:
        """List unique senders with their statistics"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/mail/senders{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListSendersResponse.model_validate(data)


class AsyncMail:
    """Asynchronous mail client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http
        self.domains = AsyncDomains(http)
        self.templates = AsyncTemplates(http)
        self.audiences = AsyncAudiences(http)
        self.contacts = AsyncContacts(http)
        self.campaigns = AsyncCampaigns(http)
        self.sequences = AsyncSequences(http)
        self.events = AsyncEvents(http)

    async def send(self, request: SendEmailRequest) -> SendEmailResponse:
        """Send a single email"""
        data = await self._http.post("/mail/send", request.model_dump(by_alias=True, exclude_none=True))
        return SendEmailResponse.model_validate(data)

    async def send_batch(self, request: SendBatchEmailRequest) -> SendBatchEmailResponse:
        """Send multiple emails in a batch (up to 100)"""
        data = await self._http.post("/mail/send/batch", request.model_dump(by_alias=True, exclude_none=True))
        return SendBatchEmailResponse.model_validate(data)

    async def send_broadcast(self, request: SendBroadcastEmailRequest) -> SendBroadcastEmailResponse:
        """Send a broadcast email (same content to multiple recipients, up to 1000)"""
        data = await self._http.post("/mail/send/broadcast", request.model_dump(by_alias=True, exclude_none=True))
        return SendBroadcastEmailResponse.model_validate(data)

    async def get(self, id: str) -> GetEmailResponse:
        """Get email details by ID"""
        data = await self._http.get(f"/mail/{id}")
        return GetEmailResponse.model_validate(data)

    async def list(self, request: ListEmailsRequest | None = None) -> ListEmailsResponse:
        """List emails with optional filters"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.status:
                params.append(f"status={request.status}")
            if request.from_:
                params.append(f"from={request.from_}")
            if request.to:
                params.append(f"to={request.to}")
            if request.subject:
                params.append(f"subject={request.subject}")
            if request.tag:
                params.append(f"tag={request.tag}")
            if request.start_date:
                date_str = request.start_date.isoformat() if isinstance(request.start_date, datetime) else request.start_date
                params.append(f"startDate={date_str}")
            if request.end_date:
                date_str = request.end_date.isoformat() if isinstance(request.end_date, datetime) else request.end_date
                params.append(f"endDate={date_str}")
            if request.sort_by:
                params.append(f"sortBy={request.sort_by}")
            if request.sort_order:
                params.append(f"sortOrder={request.sort_order}")

        query = "&".join(params)
        path = f"/mail{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListEmailsResponse.model_validate(data)

    async def resend(self, id: str) -> ResendEmailResponse:
        """Resend a previously sent email"""
        data = await self._http.post(f"/mail/{id}/resend", {})
        return ResendEmailResponse.model_validate(data)

    async def cancel(self, id: str) -> CancelEmailResponse:
        """Cancel a scheduled email"""
        data = await self._http.post(f"/mail/{id}/cancel", {})
        return CancelEmailResponse.model_validate(data)

    async def get_analytics(self) -> EmailAnalyticsResponse:
        """Get overall email analytics"""
        data = await self._http.get("/mail/analytics")
        return EmailAnalyticsResponse.model_validate(data)

    async def get_time_series_analytics(self, request: TimeSeriesAnalyticsRequest | None = None) -> TimeSeriesAnalyticsResponse:
        """Get time series analytics (daily breakdown)"""
        params: list[str] = []
        if request and request.days:
            params.append(f"days={request.days}")

        query = "&".join(params)
        path = f"/mail/analytics/timeseries{'?' + query if query else ''}"
        data = await self._http.get(path)
        return TimeSeriesAnalyticsResponse.model_validate(data)

    async def get_hourly_analytics(self) -> HourlyAnalyticsResponse:
        """Get hourly analytics"""
        data = await self._http.get("/mail/analytics/hourly")
        return HourlyAnalyticsResponse.model_validate(data)

    async def list_senders(self, request: ListSendersRequest | None = None) -> ListSendersResponse:
        """List unique senders with their statistics"""
        params: list[str] = []
        if request:
            if request.project_slug:
                params.append(f"projectSlug={request.project_slug}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/mail/senders{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListSendersResponse.model_validate(data)
