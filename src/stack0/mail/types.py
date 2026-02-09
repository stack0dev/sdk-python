"""
Stack0 Mail SDK Types
Complete type definitions for the Mail API
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from .._types import Environment, PaginatedRequest, PaginatedResponse

# Email types
EmailStatus = Literal[
    "pending",
    "sent",
    "delivered",
    "bounced",
    "failed",
    "deferred",
    "opened",
    "clicked",
    "complained",
    "unsubscribed",
]


class EmailAddress(BaseModel):
    """Email address with optional name"""

    email: str
    name: str | None = None


class Attachment(BaseModel):
    """Email attachment"""

    filename: str
    content: str  # Base64 encoded
    content_type: str | None = Field(default=None, alias="contentType")
    path: str | None = None  # URL to file

    model_config = ConfigDict(populate_by_name=True)


class SendEmailRequest(BaseModel):
    """Request to send a single email"""

    from_: str | EmailAddress = Field(alias="from")
    to: str | EmailAddress | list[str | EmailAddress]
    cc: str | EmailAddress | list[str | EmailAddress] | None = None
    bcc: str | EmailAddress | list[str | EmailAddress] | None = None
    reply_to: str | EmailAddress | None = Field(default=None, alias="replyTo")
    subject: str
    html: str | None = None
    text: str | None = None
    template_id: str | None = Field(default=None, alias="templateId")
    template_variables: dict[str, Any] | None = Field(default=None, alias="templateVariables")
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    attachments: list[Attachment] | None = None
    headers: dict[str, str] | None = None
    scheduled_at: datetime | str | None = Field(default=None, alias="scheduledAt")
    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: Environment | None = None

    model_config = ConfigDict(populate_by_name=True)


class SendEmailResponse(BaseModel):
    """Response from sending an email"""

    id: str
    from_: str = Field(alias="from")
    to: str
    subject: str
    status: str
    created_at: datetime = Field(alias="createdAt")

    model_config = ConfigDict(populate_by_name=True)


class SendBatchEmailRequest(BaseModel):
    """Request to send batch emails"""

    emails: list[SendEmailRequest]
    project_slug: str | None = Field(default=None, alias="projectSlug")

    model_config = ConfigDict(populate_by_name=True)


class BatchEmailResult(BaseModel):
    """Result for a single email in a batch"""

    id: str
    success: bool
    error: str | None = None


class SendBatchEmailResponse(BaseModel):
    """Response from sending batch emails"""

    success: bool
    data: list[BatchEmailResult]


class SendBroadcastEmailRequest(BaseModel):
    """Request to send a broadcast email"""

    from_: str | EmailAddress = Field(alias="from")
    to: list[str | EmailAddress]
    subject: str
    html: str | None = None
    text: str | None = None
    template_id: str | None = Field(default=None, alias="templateId")
    template_variables: dict[str, Any] | None = Field(default=None, alias="templateVariables")
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    scheduled_at: datetime | str | None = Field(default=None, alias="scheduledAt")
    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: Environment | None = None

    model_config = ConfigDict(populate_by_name=True)


class SendBroadcastEmailResponse(BaseModel):
    """Response from sending a broadcast email"""

    success: bool
    data: list[BatchEmailResult]
    count: int
    total_requested: int | None = Field(default=None, alias="totalRequested")
    limited_by_quota: bool | None = Field(default=None, alias="limitedByQuota")

    model_config = ConfigDict(populate_by_name=True)


class GetEmailResponse(BaseModel):
    """Response from getting an email"""

    id: str
    from_: str = Field(alias="from")
    to: str
    subject: str
    status: str
    html: str | None = None
    text: str | None = None
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    sent_at: datetime | None = Field(default=None, alias="sentAt")
    delivered_at: datetime | None = Field(default=None, alias="deliveredAt")
    opened_at: datetime | None = Field(default=None, alias="openedAt")
    clicked_at: datetime | None = Field(default=None, alias="clickedAt")
    bounced_at: datetime | None = Field(default=None, alias="bouncedAt")
    provider_message_id: str | None = Field(default=None, alias="providerMessageId")

    model_config = ConfigDict(populate_by_name=True)


class Email(BaseModel):
    """Email record"""

    id: str
    from_: str = Field(alias="from")
    to: str
    subject: str
    status: str
    cc: str | None = None
    reply_to: str | None = Field(default=None, alias="replyTo")
    message_id: str | None = Field(default=None, alias="messageId")
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    delivered_at: datetime | None = Field(default=None, alias="deliveredAt")
    opened_at: datetime | None = Field(default=None, alias="openedAt")
    clicked_at: datetime | None = Field(default=None, alias="clickedAt")
    bounced_at: datetime | None = Field(default=None, alias="bouncedAt")
    provider_message_id: str | None = Field(default=None, alias="providerMessageId")

    model_config = ConfigDict(populate_by_name=True)


class ListEmailsRequest(PaginatedRequest):
    """Request to list emails"""

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: Environment | None = None
    status: EmailStatus | None = None
    from_: str | None = Field(default=None, alias="from")
    to: str | None = None
    subject: str | None = None
    tag: str | None = None
    start_date: datetime | str | None = Field(default=None, alias="startDate")
    end_date: datetime | str | None = Field(default=None, alias="endDate")
    sort_by: Literal["createdAt", "deliveredAt", "openedAt"] | None = Field(default=None, alias="sortBy")
    sort_order: Literal["asc", "desc"] | None = Field(default=None, alias="sortOrder")

    model_config = ConfigDict(populate_by_name=True)


class ListEmailsResponse(PaginatedResponse):
    """Response from listing emails"""

    emails: list[Email]


class ResendEmailResponse(BaseModel):
    """Response from resending an email"""

    success: bool
    data: BatchEmailResult


class CancelEmailResponse(BaseModel):
    """Response from cancelling an email"""

    success: bool


class EmailAnalyticsResponse(BaseModel):
    """Email analytics response"""

    total: int
    sent: int
    delivered: int
    bounced: int
    failed: int
    delivery_rate: float = Field(alias="deliveryRate")
    open_rate: float = Field(alias="openRate")
    click_rate: float = Field(alias="clickRate")

    model_config = ConfigDict(populate_by_name=True)


class TimeSeriesAnalyticsRequest(BaseModel):
    """Request for time series analytics"""

    days: int | None = None


class TimeSeriesDataPoint(BaseModel):
    """Time series data point"""

    date: str
    sent: int
    delivered: int
    opened: int
    clicked: int
    bounced: int
    failed: int


class TimeSeriesAnalyticsResponse(BaseModel):
    """Time series analytics response"""

    data: list[TimeSeriesDataPoint]


class HourlyAnalyticsDataPoint(BaseModel):
    """Hourly analytics data point"""

    hour: int
    sent: int
    delivered: int
    opened: int
    clicked: int


class HourlyAnalyticsResponse(BaseModel):
    """Hourly analytics response"""

    data: list[HourlyAnalyticsDataPoint]


class ListSendersRequest(BaseModel):
    """Request to list senders"""

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: Environment | None = None
    search: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class Sender(BaseModel):
    """Sender statistics"""

    from_: str = Field(alias="from")
    total: int
    sent: int
    delivered: int
    bounced: int
    failed: int

    model_config = ConfigDict(populate_by_name=True)


class ListSendersResponse(BaseModel):
    """Response from listing senders"""

    senders: list[Sender]


# Domain types
DomainStatus = Literal["pending", "verified", "failed"]


class DnsRecord(BaseModel):
    """DNS record"""

    type: str
    name: str
    value: str
    priority: int | None = None


class Domain(BaseModel):
    """Email sending domain"""

    id: str
    organization_id: str = Field(alias="organizationId")
    domain: str
    status: DomainStatus
    dkim_record: list[DnsRecord] | None = Field(default=None, alias="dkimRecord")
    spf_record: DnsRecord | None = Field(default=None, alias="spfRecord")
    dmarc_record: DnsRecord | None = Field(default=None, alias="dmarcRecord")
    verification_token: str | None = Field(default=None, alias="verificationToken")
    ses_verification_record: DnsRecord | None = Field(default=None, alias="sesVerificationRecord")
    is_default: bool = Field(alias="isDefault")
    verified_at: datetime | None = Field(default=None, alias="verifiedAt")
    last_checked_at: datetime | None = Field(default=None, alias="lastCheckedAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class ListDomainsRequest(BaseModel):
    """Request to list domains"""

    project_slug: str = Field(alias="projectSlug")
    environment: Environment | None = None

    model_config = ConfigDict(populate_by_name=True)


class AddDomainRequest(BaseModel):
    """Request to add a domain"""

    domain: str


class DnsRecordsInfo(BaseModel):
    """DNS records information"""

    domain: str
    dkim_records: list[DnsRecord] = Field(alias="dkimRecords")
    spf_record: DnsRecord = Field(alias="spfRecord")
    dmarc_record: DnsRecord = Field(alias="dmarcRecord")
    verification_token: str = Field(alias="verificationToken")
    ses_verification_record: DnsRecord | None = Field(default=None, alias="sesVerificationRecord")

    model_config = ConfigDict(populate_by_name=True)


class AddDomainResponse(BaseModel):
    """Response from adding a domain"""

    domain: Domain | None = None
    dns_records: DnsRecordsInfo = Field(alias="dnsRecords")

    model_config = ConfigDict(populate_by_name=True)


class VerificationDetails(BaseModel):
    """Domain verification details"""

    domain_verified: bool = Field(alias="domainVerified")
    dkim_verified: bool = Field(alias="dkimVerified")
    verification_status: str = Field(alias="verificationStatus")
    dkim_status: str = Field(alias="dkimStatus")

    model_config = ConfigDict(populate_by_name=True)


class GetDnsRecordsResponse(BaseModel):
    """Response from getting DNS records"""

    domain: str
    dkim_records: list[DnsRecord] | None = Field(default=None, alias="dkimRecords")
    spf_record: DnsRecord | None = Field(default=None, alias="spfRecord")
    dmarc_record: DnsRecord | None = Field(default=None, alias="dmarcRecord")
    ses_verification_record: DnsRecord | None = Field(default=None, alias="sesVerificationRecord")
    status: DomainStatus
    verified_at: datetime | None = Field(default=None, alias="verifiedAt")
    verification_details: VerificationDetails | None = Field(default=None, alias="verificationDetails")

    model_config = ConfigDict(populate_by_name=True)


class VerifyDomainResponse(BaseModel):
    """Response from verifying a domain"""

    verified: bool
    message: str


class DeleteDomainResponse(BaseModel):
    """Response from deleting a domain"""

    success: bool


# Template types
class Template(BaseModel):
    """Email template"""

    id: str
    organization_id: str = Field(alias="organizationId")
    environment: Environment
    created_by_user_id: str | None = Field(default=None, alias="createdByUserId")
    name: str
    slug: str
    description: str | None = None
    subject: str
    preview_text: str | None = Field(default=None, alias="previewText")
    html: str
    text: str | None = None
    maily_json: dict[str, Any] | None = Field(default=None, alias="mailyJson")
    variables_schema: dict[str, Any] | None = Field(default=None, alias="variablesSchema")
    is_active: bool = Field(alias="isActive")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class CreateTemplateRequest(BaseModel):
    """Request to create a template"""

    environment: Environment | None = None
    name: str
    slug: str
    description: str | None = None
    subject: str
    preview_text: str | None = Field(default=None, alias="previewText")
    html: str
    text: str | None = None
    maily_json: dict[str, Any] | None = Field(default=None, alias="mailyJson")
    variables_schema: dict[str, Any] | None = Field(default=None, alias="variablesSchema")
    is_active: bool | None = Field(default=None, alias="isActive")

    model_config = ConfigDict(populate_by_name=True)


class UpdateTemplateRequest(BaseModel):
    """Request to update a template"""

    id: str
    name: str | None = None
    slug: str | None = None
    description: str | None = None
    subject: str | None = None
    preview_text: str | None = Field(default=None, alias="previewText")
    html: str | None = None
    text: str | None = None
    maily_json: dict[str, Any] | None = Field(default=None, alias="mailyJson")
    variables_schema: dict[str, Any] | None = Field(default=None, alias="variablesSchema")
    is_active: bool | None = Field(default=None, alias="isActive")

    model_config = ConfigDict(populate_by_name=True)


class ListTemplatesRequest(PaginatedRequest):
    """Request to list templates"""

    environment: Environment | None = None
    is_active: bool | None = Field(default=None, alias="isActive")
    search: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class ListTemplatesResponse(PaginatedResponse):
    """Response from listing templates"""

    templates: list[Template]


class DeleteTemplateResponse(BaseModel):
    """Response from deleting a template"""

    success: bool


class PreviewTemplateRequest(BaseModel):
    """Request to preview a template"""

    id: str
    variables: dict[str, Any]


class PreviewTemplateResponse(BaseModel):
    """Response from previewing a template"""

    subject: str
    html: str
    text: str | None = None


# Audience types
class Audience(BaseModel):
    """Contact audience/list"""

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: str
    name: str
    description: str | None = None
    total_contacts: int = Field(alias="totalContacts")
    subscribed_contacts: int = Field(alias="subscribedContacts")
    unsubscribed_contacts: int = Field(alias="unsubscribedContacts")
    created_by_user_id: str | None = Field(default=None, alias="createdByUserId")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class CreateAudienceRequest(BaseModel):
    """Request to create an audience"""

    environment: Environment | None = None
    name: str
    description: str | None = None


class UpdateAudienceRequest(BaseModel):
    """Request to update an audience"""

    id: str
    name: str | None = None
    description: str | None = None


class ListAudiencesRequest(PaginatedRequest):
    """Request to list audiences"""

    environment: Environment | None = None
    search: str | None = None


class ListAudiencesResponse(PaginatedResponse):
    """Response from listing audiences"""

    audiences: list[Audience]


class DeleteAudienceResponse(BaseModel):
    """Response from deleting an audience"""

    success: bool


class AddContactsToAudienceRequest(BaseModel):
    """Request to add contacts to an audience"""

    id: str
    contact_ids: list[str] = Field(alias="contactIds")

    model_config = ConfigDict(populate_by_name=True)


class AddContactsToAudienceResponse(BaseModel):
    """Response from adding contacts to an audience"""

    success: bool
    added: int


class RemoveContactsFromAudienceRequest(BaseModel):
    """Request to remove contacts from an audience"""

    id: str
    contact_ids: list[str] = Field(alias="contactIds")

    model_config = ConfigDict(populate_by_name=True)


class RemoveContactsFromAudienceResponse(BaseModel):
    """Response from removing contacts from an audience"""

    success: bool
    removed: int


# Contact types
ContactStatus = Literal["subscribed", "unsubscribed", "bounced", "complained"]


class MailContact(BaseModel):
    """Mail contact"""

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: str
    email: str
    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    metadata: dict[str, Any] | None = None
    status: str
    subscribed_at: datetime | None = Field(default=None, alias="subscribedAt")
    unsubscribed_at: datetime | None = Field(default=None, alias="unsubscribedAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class AudienceContact(MailContact):
    """Contact in an audience"""

    added_at: datetime | None = Field(default=None, alias="addedAt")


class CreateContactRequest(BaseModel):
    """Request to create a contact"""

    environment: Environment | None = None
    email: str
    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    metadata: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True)


class UpdateContactRequest(BaseModel):
    """Request to update a contact"""

    id: str
    email: str | None = None
    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    metadata: dict[str, Any] | None = None
    status: ContactStatus | None = None

    model_config = ConfigDict(populate_by_name=True)


class ListContactsRequest(PaginatedRequest):
    """Request to list contacts"""

    environment: Environment | None = None
    search: str | None = None
    status: ContactStatus | None = None


class ListContactsResponse(PaginatedResponse):
    """Response from listing contacts"""

    contacts: list[MailContact]


class ListAudienceContactsRequest(PaginatedRequest):
    """Request to list contacts in an audience"""

    id: str
    environment: Environment | None = None
    search: str | None = None
    status: ContactStatus | None = None


class ListAudienceContactsResponse(PaginatedResponse):
    """Response from listing audience contacts"""

    contacts: list[AudienceContact]


class DeleteContactResponse(BaseModel):
    """Response from deleting a contact"""

    success: bool


class ImportContactInput(BaseModel):
    """Input for importing a contact"""

    email: str
    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    metadata: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True)


class ImportContactsRequest(BaseModel):
    """Request to import contacts"""

    environment: Environment | None = None
    audience_id: str | None = Field(default=None, alias="audienceId")
    contacts: list[ImportContactInput]

    model_config = ConfigDict(populate_by_name=True)


class ImportContactError(BaseModel):
    """Error from importing a contact"""

    email: str
    error: str


class ImportContactsResponse(BaseModel):
    """Response from importing contacts"""

    success: bool
    imported: int
    skipped: int
    errors: list[ImportContactError]


# Campaign types
CampaignStatus = Literal["draft", "scheduled", "sending", "sent", "paused", "cancelled", "failed"]


class Campaign(BaseModel):
    """Email campaign"""

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: str
    name: str
    subject: str
    preview_text: str | None = Field(default=None, alias="previewText")
    from_email: str = Field(alias="fromEmail")
    from_name: str | None = Field(default=None, alias="fromName")
    reply_to: str | None = Field(default=None, alias="replyTo")
    template_id: str | None = Field(default=None, alias="templateId")
    html: str | None = None
    text: str | None = None
    audience_id: str | None = Field(default=None, alias="audienceId")
    status: str
    scheduled_at: datetime | None = Field(default=None, alias="scheduledAt")
    sent_at: datetime | None = Field(default=None, alias="sentAt")
    completed_at: datetime | None = Field(default=None, alias="completedAt")
    total_recipients: int = Field(alias="totalRecipients")
    sent_count: int = Field(alias="sentCount")
    delivered_count: int = Field(alias="deliveredCount")
    opened_count: int = Field(alias="openedCount")
    clicked_count: int = Field(alias="clickedCount")
    bounced_count: int = Field(alias="bouncedCount")
    failed_count: int = Field(alias="failedCount")
    tags: list[str] | None = None
    metadata: dict[str, Any] | None = None
    created_by_user_id: str | None = Field(default=None, alias="createdByUserId")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class CreateCampaignRequest(BaseModel):
    """Request to create a campaign"""

    environment: Environment | None = None
    name: str
    subject: str
    preview_text: str | None = Field(default=None, alias="previewText")
    from_email: str = Field(alias="fromEmail")
    from_name: str | None = Field(default=None, alias="fromName")
    reply_to: str | None = Field(default=None, alias="replyTo")
    template_id: str | None = Field(default=None, alias="templateId")
    html: str | None = None
    text: str | None = None
    audience_id: str | None = Field(default=None, alias="audienceId")
    scheduled_at: datetime | str | None = Field(default=None, alias="scheduledAt")
    tags: list[str] | None = None

    model_config = ConfigDict(populate_by_name=True)


class UpdateCampaignRequest(BaseModel):
    """Request to update a campaign"""

    id: str
    name: str | None = None
    subject: str | None = None
    preview_text: str | None = Field(default=None, alias="previewText")
    from_email: str | None = Field(default=None, alias="fromEmail")
    from_name: str | None = Field(default=None, alias="fromName")
    reply_to: str | None = Field(default=None, alias="replyTo")
    template_id: str | None = Field(default=None, alias="templateId")
    html: str | None = None
    text: str | None = None
    audience_id: str | None = Field(default=None, alias="audienceId")
    scheduled_at: datetime | str | None = Field(default=None, alias="scheduledAt")
    tags: list[str] | None = None

    model_config = ConfigDict(populate_by_name=True)


class ListCampaignsRequest(PaginatedRequest):
    """Request to list campaigns"""

    environment: Environment | None = None
    search: str | None = None
    status: CampaignStatus | None = None


class ListCampaignsResponse(PaginatedResponse):
    """Response from listing campaigns"""

    campaigns: list[Campaign]


class DeleteCampaignResponse(BaseModel):
    """Response from deleting a campaign"""

    success: bool


class SendCampaignRequest(BaseModel):
    """Request to send a campaign"""

    id: str
    send_now: bool | None = Field(default=None, alias="sendNow")
    scheduled_at: datetime | str | None = Field(default=None, alias="scheduledAt")

    model_config = ConfigDict(populate_by_name=True)


class SendCampaignResponse(BaseModel):
    """Response from sending a campaign"""

    success: bool
    sent_count: int = Field(alias="sentCount")
    failed_count: int = Field(alias="failedCount")
    total_recipients: int = Field(alias="totalRecipients")

    model_config = ConfigDict(populate_by_name=True)


class PauseCampaignResponse(BaseModel):
    """Response from pausing a campaign"""

    success: bool


class CancelCampaignResponse(BaseModel):
    """Response from cancelling a campaign"""

    success: bool


class CampaignStatsResponse(BaseModel):
    """Campaign statistics response"""

    total: int
    sent: int
    delivered: int
    opened: int
    clicked: int
    bounced: int
    failed: int
    delivery_rate: float = Field(alias="deliveryRate")
    open_rate: float = Field(alias="openRate")
    click_rate: float = Field(alias="clickRate")
    bounce_rate: float = Field(alias="bounceRate")

    model_config = ConfigDict(populate_by_name=True)


# Sequence types
SequenceStatus = Literal["draft", "active", "paused", "archived"]
SequenceTriggerType = Literal["manual", "event_received", "contact_added", "api", "scheduled"]
SequenceTriggerFrequency = Literal["once", "always"]
SequenceNodeType = Literal[
    "trigger",
    "email",
    "timer",
    "filter",
    "branch",
    "experiment",
    "exit",
    "add_to_list",
    "update_contact",
]
ConnectionType = Literal["default", "yes", "no", "branch", "variant"]


class Sequence(BaseModel):
    """Email sequence/automation"""

    id: str
    organization_id: str = Field(alias="organizationId")
    environment: str
    name: str
    description: str | None = None
    trigger_type: SequenceTriggerType = Field(alias="triggerType")
    trigger_frequency: SequenceTriggerFrequency = Field(alias="triggerFrequency")
    trigger_config: dict[str, Any] | None = Field(default=None, alias="triggerConfig")
    audience_filter_id: str | None = Field(default=None, alias="audienceFilterId")
    status: SequenceStatus
    total_entered: int = Field(alias="totalEntered")
    total_completed: int = Field(alias="totalCompleted")
    total_active: int = Field(alias="totalActive")
    published_at: datetime | None = Field(default=None, alias="publishedAt")
    paused_at: datetime | None = Field(default=None, alias="pausedAt")
    archived_at: datetime | None = Field(default=None, alias="archivedAt")
    created_by_user_id: str | None = Field(default=None, alias="createdByUserId")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class SequenceNode(BaseModel):
    """Sequence node"""

    id: str
    loop_id: str = Field(alias="loopId")
    node_type: SequenceNodeType = Field(alias="nodeType")
    name: str
    position_x: int = Field(alias="positionX")
    position_y: int = Field(alias="positionY")
    sort_order: int = Field(alias="sortOrder")
    config: dict[str, Any] | None = None
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class SequenceConnection(BaseModel):
    """Sequence connection between nodes"""

    id: str
    loop_id: str = Field(alias="loopId")
    source_node_id: str = Field(alias="sourceNodeId")
    target_node_id: str = Field(alias="targetNodeId")
    connection_type: ConnectionType = Field(alias="connectionType")
    label: str | None = None
    created_at: datetime = Field(alias="createdAt")

    model_config = ConfigDict(populate_by_name=True)


class SequenceWithNodes(Sequence):
    """Sequence with nodes and connections"""

    nodes: list[SequenceNode]
    connections: list[SequenceConnection]


class CreateSequenceRequest(BaseModel):
    """Request to create a sequence"""

    environment: Environment | None = None
    name: str
    description: str | None = None
    trigger_type: SequenceTriggerType = Field(alias="triggerType")
    trigger_frequency: SequenceTriggerFrequency | None = Field(default=None, alias="triggerFrequency")
    trigger_config: dict[str, Any] | None = Field(default=None, alias="triggerConfig")
    audience_filter_id: str | None = Field(default=None, alias="audienceFilterId")

    model_config = ConfigDict(populate_by_name=True)


class UpdateSequenceRequest(BaseModel):
    """Request to update a sequence"""

    id: str
    name: str | None = None
    description: str | None = None
    trigger_type: SequenceTriggerType | None = Field(default=None, alias="triggerType")
    trigger_frequency: SequenceTriggerFrequency | None = Field(default=None, alias="triggerFrequency")
    trigger_config: dict[str, Any] | None = Field(default=None, alias="triggerConfig")
    audience_filter_id: str | None = Field(default=None, alias="audienceFilterId")

    model_config = ConfigDict(populate_by_name=True)


class ListSequencesRequest(PaginatedRequest):
    """Request to list sequences"""

    environment: Environment | None = None
    search: str | None = None
    status: SequenceStatus | None = None
    trigger_type: SequenceTriggerType | None = Field(default=None, alias="triggerType")

    model_config = ConfigDict(populate_by_name=True)


class ListSequencesResponse(PaginatedResponse):
    """Response from listing sequences"""

    sequences: list[Sequence]


class DeleteSequenceResponse(BaseModel):
    """Response from deleting a sequence"""

    success: bool


class PublishSequenceResponse(BaseModel):
    """Response from publishing a sequence"""

    success: bool


class PauseSequenceResponse(BaseModel):
    """Response from pausing a sequence"""

    success: bool


class ResumeSequenceResponse(BaseModel):
    """Response from resuming a sequence"""

    success: bool


class ArchiveSequenceResponse(BaseModel):
    """Response from archiving a sequence"""

    success: bool


class CreateNodeRequest(BaseModel):
    """Request to create a sequence node"""

    id: str  # sequence ID
    node_type: SequenceNodeType = Field(alias="nodeType")
    name: str
    position_x: int = Field(alias="positionX")
    position_y: int = Field(alias="positionY")
    sort_order: int | None = Field(default=None, alias="sortOrder")
    config: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True)


class UpdateNodeRequest(BaseModel):
    """Request to update a sequence node"""

    id: str  # sequence ID
    node_id: str = Field(alias="nodeId")
    name: str | None = None
    position_x: int | None = Field(default=None, alias="positionX")
    position_y: int | None = Field(default=None, alias="positionY")
    sort_order: int | None = Field(default=None, alias="sortOrder")
    config: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True)


class UpdateNodePositionRequest(BaseModel):
    """Request to update node position"""

    id: str  # sequence ID
    node_id: str = Field(alias="nodeId")
    position_x: int = Field(alias="positionX")
    position_y: int = Field(alias="positionY")

    model_config = ConfigDict(populate_by_name=True)


class DeleteNodeResponse(BaseModel):
    """Response from deleting a node"""

    success: bool


class SetNodeEmailRequest(BaseModel):
    """Request to set email node content"""

    node_id: str = Field(alias="nodeId")
    subject: str | None = None
    preview_text: str | None = Field(default=None, alias="previewText")
    html: str | None = None
    text: str | None = None
    template_id: str | None = Field(default=None, alias="templateId")
    maily_json: dict[str, Any] | None = Field(default=None, alias="mailyJson")
    from_email: str | None = Field(default=None, alias="fromEmail")
    from_name: str | None = Field(default=None, alias="fromName")
    reply_to: str | None = Field(default=None, alias="replyTo")

    model_config = ConfigDict(populate_by_name=True)


class SetNodeTimerRequest(BaseModel):
    """Request to set timer node configuration"""

    node_id: str = Field(alias="nodeId")
    delay_amount: int = Field(alias="delayAmount")
    delay_unit: Literal["minutes", "hours", "days", "weeks"] = Field(alias="delayUnit")
    wait_until_time: str | None = Field(default=None, alias="waitUntilTime")
    wait_until_timezone: str | None = Field(default=None, alias="waitUntilTimezone")

    model_config = ConfigDict(populate_by_name=True)


class SetNodeFilterRequest(BaseModel):
    """Request to set filter node configuration"""

    node_id: str = Field(alias="nodeId")
    conditions: dict[str, Any]
    non_match_action: Literal["stop", "continue"] | None = Field(default=None, alias="nonMatchAction")

    model_config = ConfigDict(populate_by_name=True)


class BranchConfig(BaseModel):
    """Branch configuration"""

    name: str
    conditions: dict[str, Any]


class SetNodeBranchRequest(BaseModel):
    """Request to set branch node configuration"""

    node_id: str = Field(alias="nodeId")
    branches: list[BranchConfig]
    has_default_branch: bool | None = Field(default=None, alias="hasDefaultBranch")

    model_config = ConfigDict(populate_by_name=True)


class VariantConfig(BaseModel):
    """Experiment variant configuration"""

    name: str
    weight: int


class SetNodeExperimentRequest(BaseModel):
    """Request to set experiment node configuration"""

    node_id: str = Field(alias="nodeId")
    sample_size: int | None = Field(default=None, alias="sampleSize")
    variants: list[VariantConfig]

    model_config = ConfigDict(populate_by_name=True)


class CreateConnectionRequest(BaseModel):
    """Request to create a connection between nodes"""

    id: str  # sequence ID
    source_node_id: str = Field(alias="sourceNodeId")
    target_node_id: str = Field(alias="targetNodeId")
    connection_type: ConnectionType | None = Field(default=None, alias="connectionType")
    label: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class DeleteConnectionResponse(BaseModel):
    """Response from deleting a connection"""

    success: bool


# Sequence entry types
SequenceEntryStatus = Literal["active", "paused", "completed", "stopped", "failed"]


class SequenceEntry(BaseModel):
    """Sequence entry (contact in sequence)"""

    id: str
    loop_id: str = Field(alias="loopId")
    contact_id: str = Field(alias="contactId")
    current_node_id: str | None = Field(default=None, alias="currentNodeId")
    status: SequenceEntryStatus
    entered_at: datetime = Field(alias="enteredAt")
    exited_at: datetime | None = Field(default=None, alias="exitedAt")
    exit_reason: str | None = Field(default=None, alias="exitReason")
    contact: MailContact | None = None

    model_config = ConfigDict(populate_by_name=True)


class ListSequenceEntriesRequest(PaginatedRequest):
    """Request to list sequence entries"""

    id: str  # sequence ID
    status: SequenceEntryStatus | None = None


class ListSequenceEntriesResponse(PaginatedResponse):
    """Response from listing sequence entries"""

    entries: list[SequenceEntry]


class AddContactToSequenceRequest(BaseModel):
    """Request to add a contact to a sequence"""

    id: str  # sequence ID
    contact_id: str = Field(alias="contactId")

    model_config = ConfigDict(populate_by_name=True)


class RemoveContactFromSequenceRequest(BaseModel):
    """Request to remove a contact from a sequence"""

    id: str  # sequence ID
    entry_id: str = Field(alias="entryId")
    reason: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class RemoveContactFromSequenceResponse(BaseModel):
    """Response from removing a contact from a sequence"""

    success: bool


class NodeAnalytics(BaseModel):
    """Node analytics"""

    node_id: str = Field(alias="nodeId")
    entered: int
    exited: int
    emails_sent: int = Field(alias="emailsSent")
    emails_delivered: int = Field(alias="emailsDelivered")
    emails_opened: int = Field(alias="emailsOpened")
    emails_clicked: int = Field(alias="emailsClicked")
    emails_bounced: int = Field(alias="emailsBounced")
    passed: int
    filtered: int

    model_config = ConfigDict(populate_by_name=True)


class SequenceAnalyticsData(BaseModel):
    """Sequence analytics summary"""

    total_entered: int = Field(alias="totalEntered")
    total_completed: int = Field(alias="totalCompleted")
    total_active: int = Field(alias="totalActive")

    model_config = ConfigDict(populate_by_name=True)


class SequenceAnalyticsResponse(BaseModel):
    """Sequence analytics response"""

    sequence: SequenceAnalyticsData
    status_breakdown: dict[str, int] = Field(alias="statusBreakdown")
    node_analytics: list[NodeAnalytics] = Field(alias="nodeAnalytics")

    model_config = ConfigDict(populate_by_name=True)


# Event types
class EventProperty(BaseModel):
    """Event property definition"""

    name: str
    type: Literal["string", "number", "boolean", "date", "object", "array"]
    description: str | None = None
    required: bool | None = None


class EventPropertiesSchema(BaseModel):
    """Event properties schema"""

    properties: list[EventProperty]


class MailEvent(BaseModel):
    """Mail event definition"""

    id: str
    organization_id: str = Field(alias="organizationId")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: str
    name: str
    description: str | None = None
    properties_schema: EventPropertiesSchema | None = Field(default=None, alias="propertiesSchema")
    total_received: int = Field(alias="totalReceived")
    last_received_at: datetime | None = Field(default=None, alias="lastReceivedAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")

    model_config = ConfigDict(populate_by_name=True)


class CreateEventRequest(BaseModel):
    """Request to create an event"""

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: Environment | None = None
    name: str
    description: str | None = None
    properties_schema: EventPropertiesSchema | None = Field(default=None, alias="propertiesSchema")

    model_config = ConfigDict(populate_by_name=True)


class UpdateEventRequest(BaseModel):
    """Request to update an event"""

    id: str
    name: str | None = None
    description: str | None = None
    properties_schema: EventPropertiesSchema | None = Field(default=None, alias="propertiesSchema")

    model_config = ConfigDict(populate_by_name=True)


class ListEventsRequest(PaginatedRequest):
    """Request to list events"""

    project_slug: str | None = Field(default=None, alias="projectSlug")
    environment: Environment | None = None
    search: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class ListEventsResponse(PaginatedResponse):
    """Response from listing events"""

    events: list[MailEvent]


class DeleteEventResponse(BaseModel):
    """Response from deleting an event"""

    success: bool


class TrackEventRequest(BaseModel):
    """Request to track an event"""

    environment: Environment | None = None
    event_name: str = Field(alias="eventName")
    contact_id: str | None = Field(default=None, alias="contactId")
    contact_email: str | None = Field(default=None, alias="contactEmail")
    properties: dict[str, Any] | None = None

    model_config = ConfigDict(populate_by_name=True)


class TrackEventResponse(BaseModel):
    """Response from tracking an event"""

    success: bool
    event_occurrence_id: str | None = Field(default=None, alias="eventOccurrenceId")
    error: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class BatchTrackEventInput(BaseModel):
    """Input for batch tracking an event"""

    event_name: str = Field(alias="eventName")
    contact_id: str | None = Field(default=None, alias="contactId")
    contact_email: str | None = Field(default=None, alias="contactEmail")
    properties: dict[str, Any] | None = None
    timestamp: datetime | str | None = None

    model_config = ConfigDict(populate_by_name=True)


class BatchTrackEventsRequest(BaseModel):
    """Request to batch track events"""

    environment: Environment | None = None
    events: list[BatchTrackEventInput]


class BatchTrackEventResult(BaseModel):
    """Result for a single event in batch tracking"""

    success: bool
    event_occurrence_id: str | None = Field(default=None, alias="eventOccurrenceId")
    error: str | None = None

    model_config = ConfigDict(populate_by_name=True)


class BatchTrackEventsResponse(BaseModel):
    """Response from batch tracking events"""

    success: bool
    results: list[BatchTrackEventResult]
    total_processed: int = Field(alias="totalProcessed")
    total_failed: int = Field(alias="totalFailed")

    model_config = ConfigDict(populate_by_name=True)


class EventOccurrence(BaseModel):
    """Event occurrence"""

    id: str
    event_id: str = Field(alias="eventId")
    contact_id: str = Field(alias="contactId")
    properties: dict[str, Any] | None = None
    processed: bool
    processed_at: datetime | None = Field(default=None, alias="processedAt")
    created_at: datetime = Field(alias="createdAt")

    model_config = ConfigDict(populate_by_name=True)


class ListEventOccurrencesRequest(PaginatedRequest):
    """Request to list event occurrences"""

    event_id: str | None = Field(default=None, alias="eventId")
    contact_id: str | None = Field(default=None, alias="contactId")
    start_date: datetime | str | None = Field(default=None, alias="startDate")
    end_date: datetime | str | None = Field(default=None, alias="endDate")

    model_config = ConfigDict(populate_by_name=True)


class ListEventOccurrencesResponse(PaginatedResponse):
    """Response from listing event occurrences"""

    occurrences: list[EventOccurrence]


class DailyCount(BaseModel):
    """Daily count"""

    date: str
    count: int


class EventAnalyticsResponse(BaseModel):
    """Event analytics response"""

    total_received: int = Field(alias="totalReceived")
    last_received_at: datetime | None = Field(default=None, alias="lastReceivedAt")
    unique_contacts: int = Field(alias="uniqueContacts")
    daily_counts: list[DailyCount] = Field(alias="dailyCounts")

    model_config = ConfigDict(populate_by_name=True)
