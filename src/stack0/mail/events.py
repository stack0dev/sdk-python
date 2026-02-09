"""
Events client for Stack0 Mail API
"""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from .types import (
    BatchTrackEventsRequest,
    BatchTrackEventsResponse,
    CreateEventRequest,
    DeleteEventResponse,
    EventAnalyticsResponse,
    ListEventOccurrencesRequest,
    ListEventOccurrencesResponse,
    ListEventsRequest,
    ListEventsResponse,
    MailEvent,
    TrackEventRequest,
    TrackEventResponse,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class Events:
    """Synchronous events client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list(self, request: ListEventsRequest | None = None) -> ListEventsResponse:
        """List all event definitions"""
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
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/mail/events{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListEventsResponse.model_validate(data)

    def get(self, id: str) -> MailEvent:
        """Get an event definition by ID"""
        data = self._http.get(f"/mail/events/{id}")
        return MailEvent.model_validate(data)

    def create(self, request: CreateEventRequest) -> MailEvent:
        """Create a new event definition"""
        data = self._http.post("/mail/events", request.model_dump(by_alias=True, exclude_none=True))
        return MailEvent.model_validate(data)

    def update(self, id: str, request: CreateEventRequest) -> MailEvent:
        """Update an event definition"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        data = self._http.put(f"/mail/events/{id}", body)
        return MailEvent.model_validate(data)

    def delete(self, id: str) -> DeleteEventResponse:
        """Delete an event definition"""
        data = self._http.delete(f"/mail/events/{id}")
        return DeleteEventResponse.model_validate(data)

    def track(self, request: TrackEventRequest) -> TrackEventResponse:
        """Track a single event"""
        data = self._http.post("/mail/events/track", request.model_dump(by_alias=True, exclude_none=True))
        return TrackEventResponse.model_validate(data)

    def track_batch(self, request: BatchTrackEventsRequest) -> BatchTrackEventsResponse:
        """Track multiple events in a batch (max 100)"""
        data = self._http.post("/mail/events/track/batch", request.model_dump(by_alias=True, exclude_none=True))
        return BatchTrackEventsResponse.model_validate(data)

    def list_occurrences(self, request: ListEventOccurrencesRequest | None = None) -> ListEventOccurrencesResponse:
        """List event occurrences"""
        params: list[str] = []
        if request:
            if request.event_id:
                params.append(f"eventId={request.event_id}")
            if request.contact_id:
                params.append(f"contactId={request.contact_id}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.start_date:
                date_str = request.start_date.isoformat() if isinstance(request.start_date, datetime) else request.start_date
                params.append(f"startDate={date_str}")
            if request.end_date:
                date_str = request.end_date.isoformat() if isinstance(request.end_date, datetime) else request.end_date
                params.append(f"endDate={date_str}")

        query = "&".join(params)
        path = f"/mail/events/occurrences{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListEventOccurrencesResponse.model_validate(data)

    def get_analytics(self, id: str) -> EventAnalyticsResponse:
        """Get analytics for an event"""
        data = self._http.get(f"/mail/events/analytics/{id}")
        return EventAnalyticsResponse.model_validate(data)


class AsyncEvents:
    """Asynchronous events client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list(self, request: ListEventsRequest | None = None) -> ListEventsResponse:
        """List all event definitions"""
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
            if request.search:
                params.append(f"search={request.search}")

        query = "&".join(params)
        path = f"/mail/events{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListEventsResponse.model_validate(data)

    async def get(self, id: str) -> MailEvent:
        """Get an event definition by ID"""
        data = await self._http.get(f"/mail/events/{id}")
        return MailEvent.model_validate(data)

    async def create(self, request: CreateEventRequest) -> MailEvent:
        """Create a new event definition"""
        data = await self._http.post("/mail/events", request.model_dump(by_alias=True, exclude_none=True))
        return MailEvent.model_validate(data)

    async def update(self, id: str, request: CreateEventRequest) -> MailEvent:
        """Update an event definition"""
        body = request.model_dump(by_alias=True, exclude_none=True)
        data = await self._http.put(f"/mail/events/{id}", body)
        return MailEvent.model_validate(data)

    async def delete(self, id: str) -> DeleteEventResponse:
        """Delete an event definition"""
        data = await self._http.delete(f"/mail/events/{id}")
        return DeleteEventResponse.model_validate(data)

    async def track(self, request: TrackEventRequest) -> TrackEventResponse:
        """Track a single event"""
        data = await self._http.post("/mail/events/track", request.model_dump(by_alias=True, exclude_none=True))
        return TrackEventResponse.model_validate(data)

    async def track_batch(self, request: BatchTrackEventsRequest) -> BatchTrackEventsResponse:
        """Track multiple events in a batch (max 100)"""
        data = await self._http.post("/mail/events/track/batch", request.model_dump(by_alias=True, exclude_none=True))
        return BatchTrackEventsResponse.model_validate(data)

    async def list_occurrences(self, request: ListEventOccurrencesRequest | None = None) -> ListEventOccurrencesResponse:
        """List event occurrences"""
        params: list[str] = []
        if request:
            if request.event_id:
                params.append(f"eventId={request.event_id}")
            if request.contact_id:
                params.append(f"contactId={request.contact_id}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.offset:
                params.append(f"offset={request.offset}")
            if request.start_date:
                date_str = request.start_date.isoformat() if isinstance(request.start_date, datetime) else request.start_date
                params.append(f"startDate={date_str}")
            if request.end_date:
                date_str = request.end_date.isoformat() if isinstance(request.end_date, datetime) else request.end_date
                params.append(f"endDate={date_str}")

        query = "&".join(params)
        path = f"/mail/events/occurrences{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListEventOccurrencesResponse.model_validate(data)

    async def get_analytics(self, id: str) -> EventAnalyticsResponse:
        """Get analytics for an event"""
        data = await self._http.get(f"/mail/events/analytics/{id}")
        return EventAnalyticsResponse.model_validate(data)
