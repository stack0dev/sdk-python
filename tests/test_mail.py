"""
Tests for the Mail module
"""

from __future__ import annotations

from datetime import datetime

import pytest

from stack0.mail import AsyncMail, Mail
from stack0.mail.audiences import Audiences
from stack0.mail.campaigns import Campaigns
from stack0.mail.contacts import Contacts
from stack0.mail.domains import Domains
from stack0.mail.events import Events
from stack0.mail.sequences import Sequences
from stack0.mail.templates import Templates
from stack0.mail.types import (
    AddContactsToAudienceRequest,
    CreateAudienceRequest,
    CreateCampaignRequest,
    CreateContactRequest,
    CreateEventRequest,
    CreateSequenceRequest,
    CreateTemplateRequest,
    ListEmailsRequest,
    SendBatchEmailRequest,
    SendBroadcastEmailRequest,
    SendEmailRequest,
    TimeSeriesAnalyticsRequest,
    TrackEventRequest,
)
from tests.conftest import MockAsyncHTTPClient, MockHTTPClient


class TestMail:
    """Tests for synchronous Mail client"""

    def test_send_email(self) -> None:
        """Test sending a single email"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/send": {
                "id": "email_123",
                "from": "noreply@example.com",
                "to": "user@example.com",
                "subject": "Test Email",
                "status": "sent",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.send(SendEmailRequest(
            from_="noreply@example.com",
            to="user@example.com",
            subject="Test Email",
            html="<p>Hello World</p>",
        ))

        assert response.id == "email_123"
        assert response.status == "sent"
        assert len(mock_http.requests) == 1
        assert mock_http.requests[0]["method"] == "POST"
        assert mock_http.requests[0]["path"] == "/mail/send"

    def test_send_email_with_all_options(self) -> None:
        """Test sending email with all options"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/send": {
                "id": "email_456",
                "from": "noreply@example.com",
                "to": "user1@example.com",
                "subject": "Test Email",
                "status": "queued",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.send(SendEmailRequest(
            from_="noreply@example.com",
            to=["user1@example.com", "user2@example.com"],
            subject="Test Email",
            html="<p>Hello World</p>",
            cc=["cc@example.com"],
            bcc=["bcc@example.com"],
            reply_to="reply@example.com",
            headers={"X-Custom": "header"},
            tags=["test", "important"],
            metadata={"campaign": "test"},
        ))

        assert response.id == "email_456"
        assert len(mock_http.requests) == 1
        body = mock_http.requests[0]["body"]
        assert body["from"] == "noreply@example.com"
        assert body["to"] == ["user1@example.com", "user2@example.com"]
        assert body["cc"] == ["cc@example.com"]
        assert body["tags"] == ["test", "important"]

    def test_send_batch_emails(self) -> None:
        """Test sending batch emails"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/send/batch": {
                "success": True,
                "data": [
                    {"id": "email_1", "success": True},
                    {"id": "email_2", "success": True},
                ]
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.send_batch(SendBatchEmailRequest(
            emails=[
                SendEmailRequest(
                    from_="noreply@example.com",
                    to="user1@example.com",
                    subject="Test 1",
                    html="<p>Hello 1</p>",
                ),
                SendEmailRequest(
                    from_="noreply@example.com",
                    to="user2@example.com",
                    subject="Test 2",
                    html="<p>Hello 2</p>",
                ),
            ]
        ))

        assert response.success is True
        assert len(response.data) == 2

    def test_send_broadcast_email(self) -> None:
        """Test sending broadcast email"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/send/broadcast": {
                "success": True,
                "data": [
                    {"id": "email_1", "success": True},
                    {"id": "email_2", "success": True},
                ],
                "count": 2,
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.send_broadcast(SendBroadcastEmailRequest(
            from_="newsletter@example.com",
            to=["user1@example.com", "user2@example.com"],
            subject="Newsletter",
            html="<p>Newsletter content</p>",
        ))

        assert response.success is True
        assert response.count == 2

    def test_get_email(self) -> None:
        """Test getting an email by ID"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/email_123": {
                "id": "email_123",
                "from": "noreply@example.com",
                "to": "user@example.com",
                "subject": "Test Email",
                "status": "delivered",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        mail = Mail(mock_http)  # type: ignore

        email = mail.get("email_123")

        assert email.id == "email_123"
        assert email.status == "delivered"

    def test_list_emails(self) -> None:
        """Test listing emails"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail": {
                "emails": [
                    {
                        "id": "email_1",
                        "from": "noreply@example.com",
                        "to": "user1@example.com",
                        "subject": "Test 1",
                        "status": "sent",
                        "createdAt": "2024-01-15T10:00:00Z",
                    },
                    {
                        "id": "email_2",
                        "from": "noreply@example.com",
                        "to": "user2@example.com",
                        "subject": "Test 2",
                        "status": "delivered",
                        "createdAt": "2024-01-15T11:00:00Z",
                    },
                ],
                "total": 2,
                "limit": 10,
                "offset": 0,
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.list(ListEmailsRequest(
            limit=10,
            status="sent",
        ))

        assert len(response.emails) == 2
        assert response.total == 2

    def test_resend_email(self) -> None:
        """Test resending an email"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/email_123/resend": {
                "success": True,
                "data": {"id": "email_124", "success": True},
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.resend("email_123")

        assert response.success is True
        assert response.data.id == "email_124"

    def test_cancel_email(self) -> None:
        """Test cancelling a scheduled email"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/email_123/cancel": {
                "success": True,
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.cancel("email_123")

        assert response.success is True

    def test_get_analytics(self) -> None:
        """Test getting email analytics"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/analytics": {
                "total": 1000,
                "sent": 950,
                "delivered": 900,
                "bounced": 50,
                "failed": 25,
                "deliveryRate": 0.95,
                "openRate": 0.35,
                "clickRate": 0.12,
            }
        })
        mail = Mail(mock_http)  # type: ignore

        analytics = mail.get_analytics()

        assert analytics.total == 1000
        assert analytics.sent == 950
        assert analytics.delivery_rate == 0.95
        assert analytics.open_rate == 0.35

    def test_get_time_series_analytics(self) -> None:
        """Test getting time series analytics"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/analytics/timeseries": {
                "data": [
                    {"date": "2024-01-01", "sent": 100, "delivered": 95, "opened": 50, "clicked": 25, "bounced": 3, "failed": 2},
                    {"date": "2024-01-02", "sent": 120, "delivered": 115, "opened": 60, "clicked": 30, "bounced": 4, "failed": 1},
                ]
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.get_time_series_analytics(TimeSeriesAnalyticsRequest(days=7))

        assert len(response.data) == 2
        assert response.data[0].sent == 100

    def test_get_hourly_analytics(self) -> None:
        """Test getting hourly analytics"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/analytics/hourly": {
                "data": [
                    {"hour": 0, "sent": 10, "delivered": 9, "opened": 5, "clicked": 2},
                    {"hour": 1, "sent": 5, "delivered": 5, "opened": 3, "clicked": 1},
                ]
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.get_hourly_analytics()

        assert len(response.data) == 2
        assert response.data[0].hour == 0

    def test_list_senders(self) -> None:
        """Test listing senders"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/senders": {
                "senders": [
                    {"from": "noreply@example.com", "total": 500, "sent": 500, "delivered": 480, "bounced": 15, "failed": 5},
                    {"from": "newsletter@example.com", "total": 200, "sent": 200, "delivered": 195, "bounced": 3, "failed": 2},
                ]
            }
        })
        mail = Mail(mock_http)  # type: ignore

        response = mail.list_senders()

        assert len(response.senders) == 2


class TestDomains:
    """Tests for Domains sub-client"""

    def test_list_domains(self) -> None:
        """Test listing domains"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/domains": [
                {
                    "id": "domain_1",
                    "organizationId": "org_1",
                    "domain": "example.com",
                    "status": "verified",
                    "isDefault": True,
                    "createdAt": "2024-01-01T00:00:00Z",
                },
            ]
        })
        domains = Domains(mock_http)  # type: ignore

        result = domains.list()

        assert len(result) == 1
        assert result[0].domain == "example.com"
        assert result[0].is_default is True

    def test_add_domain(self) -> None:
        """Test adding a domain"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/domains": {
                "domain": {
                    "id": "domain_new",
                    "organizationId": "org_1",
                    "domain": "newdomain.com",
                    "status": "pending",
                    "isDefault": False,
                    "createdAt": "2024-01-15T00:00:00Z",
                },
                "dnsRecords": {
                    "domain": "newdomain.com",
                    "dkimRecords": [],
                    "spfRecord": {"type": "TXT", "name": "newdomain.com", "value": "v=spf1 include:stack0.dev ~all"},
                    "dmarcRecord": {"type": "TXT", "name": "_dmarc.newdomain.com", "value": "v=DMARC1; p=none"},
                    "verificationToken": "abc123",
                }
            }
        })
        domains = Domains(mock_http)  # type: ignore

        response = domains.add("newdomain.com")

        assert response.domain is not None
        assert response.domain.domain == "newdomain.com"
        assert response.dns_records.verification_token == "abc123"

    def test_verify_domain(self) -> None:
        """Test verifying a domain"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/domains/domain_1/verify": {
                "verified": True,
                "message": "Domain verified successfully",
            }
        })
        domains = Domains(mock_http)  # type: ignore

        response = domains.verify("domain_1")

        assert response.verified is True

    def test_delete_domain(self) -> None:
        """Test deleting a domain"""
        mock_http = MockHTTPClient(responses={
            "DELETE:/mail/domains/domain_1": {
                "success": True,
            }
        })
        domains = Domains(mock_http)  # type: ignore

        response = domains.delete("domain_1")

        assert response.success is True


class TestTemplates:
    """Tests for Templates sub-client"""

    def test_create_template(self) -> None:
        """Test creating a template"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/templates": {
                "id": "template_1",
                "organizationId": "org_1",
                "environment": "production",
                "name": "Welcome Email",
                "slug": "welcome-email",
                "subject": "Welcome to our service",
                "html": "<p>Welcome!</p>",
                "isActive": True,
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        templates = Templates(mock_http)  # type: ignore

        template = templates.create(CreateTemplateRequest(
            name="Welcome Email",
            slug="welcome-email",
            subject="Welcome to our service",
            html="<p>Welcome!</p>",
        ))

        assert template.id == "template_1"
        assert template.slug == "welcome-email"

    def test_get_template(self) -> None:
        """Test getting a template"""
        mock_http = MockHTTPClient(responses={
            "GET:/mail/templates/template_1": {
                "id": "template_1",
                "organizationId": "org_1",
                "environment": "production",
                "name": "Welcome Email",
                "slug": "welcome-email",
                "subject": "Welcome",
                "html": "<p>Welcome!</p>",
                "isActive": True,
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        templates = Templates(mock_http)  # type: ignore

        template = templates.get("template_1")

        assert template.id == "template_1"


class TestAudiences:
    """Tests for Audiences sub-client"""

    def test_create_audience(self) -> None:
        """Test creating an audience"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/audiences": {
                "id": "audience_1",
                "organizationId": "org_1",
                "environment": "production",
                "name": "Newsletter Subscribers",
                "description": "Subscribers to our newsletter",
                "totalContacts": 0,
                "subscribedContacts": 0,
                "unsubscribedContacts": 0,
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        audiences = Audiences(mock_http)  # type: ignore

        audience = audiences.create(CreateAudienceRequest(
            name="Newsletter Subscribers",
            description="Subscribers to our newsletter",
        ))

        assert audience.id == "audience_1"
        assert audience.name == "Newsletter Subscribers"

    def test_add_contacts_to_audience(self) -> None:
        """Test adding contacts to an audience"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/audiences/audience_1/contacts": {
                "success": True,
                "added": 3,
            }
        })
        audiences = Audiences(mock_http)  # type: ignore

        response = audiences.add_contacts(AddContactsToAudienceRequest(
            id="audience_1",
            contact_ids=["contact_1", "contact_2", "contact_3"],
        ))

        assert response.success is True
        assert response.added == 3


class TestContacts:
    """Tests for Contacts sub-client"""

    def test_create_contact(self) -> None:
        """Test creating a contact"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/contacts": {
                "id": "contact_1",
                "organizationId": "org_1",
                "environment": "production",
                "email": "user@example.com",
                "firstName": "John",
                "lastName": "Doe",
                "status": "subscribed",
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        contacts = Contacts(mock_http)  # type: ignore

        contact = contacts.create(CreateContactRequest(
            email="user@example.com",
            first_name="John",
            last_name="Doe",
        ))

        assert contact.id == "contact_1"
        assert contact.email == "user@example.com"
        assert contact.first_name == "John"


class TestCampaigns:
    """Tests for Campaigns sub-client"""

    def test_create_campaign(self) -> None:
        """Test creating a campaign"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/campaigns": {
                "id": "campaign_1",
                "organizationId": "org_1",
                "environment": "production",
                "name": "Summer Sale",
                "subject": "Summer Sale is Here!",
                "fromEmail": "marketing@example.com",
                "status": "draft",
                "totalRecipients": 0,
                "sentCount": 0,
                "deliveredCount": 0,
                "openedCount": 0,
                "clickedCount": 0,
                "bouncedCount": 0,
                "failedCount": 0,
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        campaigns = Campaigns(mock_http)  # type: ignore

        campaign = campaigns.create(CreateCampaignRequest(
            name="Summer Sale",
            subject="Summer Sale is Here!",
            from_email="marketing@example.com",
            html="<p>Summer sale content</p>",
        ))

        assert campaign.id == "campaign_1"
        assert campaign.status == "draft"


class TestSequences:
    """Tests for Sequences sub-client"""

    def test_create_sequence(self) -> None:
        """Test creating a sequence"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/sequences": {
                "id": "sequence_1",
                "organizationId": "org_1",
                "environment": "production",
                "name": "Onboarding",
                "triggerType": "manual",
                "triggerFrequency": "once",
                "status": "draft",
                "totalEntered": 0,
                "totalCompleted": 0,
                "totalActive": 0,
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        sequences = Sequences(mock_http)  # type: ignore

        sequence = sequences.create(CreateSequenceRequest(
            name="Onboarding",
            trigger_type="manual",
        ))

        assert sequence.id == "sequence_1"
        assert sequence.trigger_type == "manual"


class TestEvents:
    """Tests for Events sub-client"""

    def test_create_event(self) -> None:
        """Test creating an event"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/events": {
                "id": "event_1",
                "organizationId": "org_1",
                "environment": "production",
                "name": "user_signed_up",
                "totalReceived": 0,
                "createdAt": "2024-01-15T00:00:00Z",
            }
        })
        events = Events(mock_http)  # type: ignore

        event = events.create(CreateEventRequest(
            name="user_signed_up",
            description="Triggered when a user signs up",
        ))

        assert event.id == "event_1"
        assert event.name == "user_signed_up"

    def test_track_event(self) -> None:
        """Test tracking an event"""
        mock_http = MockHTTPClient(responses={
            "POST:/mail/events/track": {
                "success": True,
                "eventOccurrenceId": "occurrence_1",
            }
        })
        events = Events(mock_http)  # type: ignore

        response = events.track(TrackEventRequest(
            event_name="user_signed_up",
            contact_email="user@example.com",
            properties={"plan": "pro"},
        ))

        assert response.success is True
        assert response.event_occurrence_id == "occurrence_1"


class TestAsyncMail:
    """Tests for async Mail client"""

    @pytest.mark.asyncio
    async def test_send_email(self) -> None:
        """Test sending a single email asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "POST:/mail/send": {
                "id": "email_789",
                "from": "noreply@example.com",
                "to": "user@example.com",
                "subject": "Test Email",
                "status": "sent",
                "createdAt": "2024-01-15T10:00:00Z",
            }
        })
        mail = AsyncMail(mock_http)  # type: ignore

        response = await mail.send(SendEmailRequest(
            from_="noreply@example.com",
            to="user@example.com",
            subject="Test Email",
            text="Hello World",
        ))

        assert response.id == "email_789"
        assert response.status == "sent"
        assert len(mock_http.requests) == 1

    @pytest.mark.asyncio
    async def test_list_emails(self) -> None:
        """Test listing emails asynchronously"""
        mock_http = MockAsyncHTTPClient(responses={
            "GET:/mail": {
                "emails": [
                    {
                        "id": "email_1",
                        "from": "noreply@example.com",
                        "to": "user@example.com",
                        "subject": "Test",
                        "status": "sent",
                        "createdAt": "2024-01-15T10:00:00Z",
                    }
                ],
                "total": 1,
                "limit": 10,
                "offset": 0,
            }
        })
        mail = AsyncMail(mock_http)  # type: ignore

        response = await mail.list()

        assert len(response.emails) == 1
