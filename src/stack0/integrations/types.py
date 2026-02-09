"""
Type definitions for Stack0 Integrations API
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


# Base types
SortOrder = Literal["asc", "desc"]
ConnectorCategory = Literal["crm", "storage", "communication", "productivity"]
ConnectionStatus = Literal["pending", "connected", "error", "disconnected"]
IntegrationEnvironment = Literal["sandbox", "production"]


class ListOptions(BaseModel):
    """Options for list operations"""
    model_config = ConfigDict(populate_by_name=True)

    cursor: str | None = None
    limit: int | None = None
    sort_by: str | None = Field(default=None, alias="sortBy")
    sort_order: SortOrder | None = Field(default=None, alias="sortOrder")
    filters: dict[str, Any] | None = None


class PaginatedResult(BaseModel):
    """Paginated result wrapper"""
    model_config = ConfigDict(populate_by_name=True)

    data: list[Any]
    next_cursor: str | None = Field(default=None, alias="nextCursor")
    has_more: bool = Field(alias="hasMore")
    total_count: int | None = Field(default=None, alias="totalCount")


# Connector types
class Connector(BaseModel):
    """Connector definition"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    slug: str
    name: str
    description: str | None = None
    category: ConnectorCategory
    icon_url: str | None = Field(default=None, alias="iconUrl")
    website_url: str | None = Field(default=None, alias="websiteUrl")
    is_enabled: bool = Field(alias="isEnabled")


class Connection(BaseModel):
    """Connection to a third-party service"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    connector_id: str = Field(alias="connectorId")
    connector_slug: str = Field(alias="connectorSlug")
    name: str | None = None
    status: ConnectionStatus
    external_account_id: str | None = Field(default=None, alias="externalAccountId")
    external_account_name: str | None = Field(default=None, alias="externalAccountName")
    last_synced_at: datetime | None = Field(default=None, alias="lastSyncedAt")
    last_used_at: datetime | None = Field(default=None, alias="lastUsedAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")


# Shared types
AddressType = Literal["work", "home", "billing", "shipping", "headquarters", "other"]
PhoneType = Literal["work", "home", "mobile", "fax", "other"]
EmailType = Literal["work", "personal", "other"]


class Address(BaseModel):
    """Address"""
    model_config = ConfigDict(populate_by_name=True)

    type: AddressType | None = None
    street: str | None = None
    city: str | None = None
    state: str | None = None
    postal_code: str | None = Field(default=None, alias="postalCode")
    country: str | None = None


class PhoneNumber(BaseModel):
    """Phone number"""
    model_config = ConfigDict(populate_by_name=True)

    type: PhoneType | None = None
    number: str
    is_primary: bool | None = Field(default=None, alias="isPrimary")


class IntegrationEmailAddress(BaseModel):
    """Email address"""
    model_config = ConfigDict(populate_by_name=True)

    type: EmailType | None = None
    email: str
    is_primary: bool | None = Field(default=None, alias="isPrimary")


# CRM types
class Contact(BaseModel):
    """CRM contact"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    email: str | None = None
    emails: list[IntegrationEmailAddress] | None = None
    phone: str | None = None
    phones: list[PhoneNumber] | None = None
    title: str | None = None
    department: str | None = None
    company_id: str | None = Field(default=None, alias="companyId")
    company_name: str | None = Field(default=None, alias="companyName")
    addresses: list[Address] | None = None
    website: str | None = None
    description: str | None = None
    owner_id: str | None = Field(default=None, alias="ownerId")
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class CreateContactInput(BaseModel):
    """Input for creating a contact"""
    model_config = ConfigDict(populate_by_name=True)

    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    email: str | None = None
    emails: list[IntegrationEmailAddress] | None = None
    phone: str | None = None
    phones: list[PhoneNumber] | None = None
    title: str | None = None
    department: str | None = None
    company_id: str | None = Field(default=None, alias="companyId")
    company_name: str | None = Field(default=None, alias="companyName")
    addresses: list[Address] | None = None
    website: str | None = None
    description: str | None = None
    owner_id: str | None = Field(default=None, alias="ownerId")
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")


class UpdateContactInput(BaseModel):
    """Input for updating a contact"""
    model_config = ConfigDict(populate_by_name=True)

    first_name: str | None = Field(default=None, alias="firstName")
    last_name: str | None = Field(default=None, alias="lastName")
    email: str | None = None
    emails: list[IntegrationEmailAddress] | None = None
    phone: str | None = None
    phones: list[PhoneNumber] | None = None
    title: str | None = None
    department: str | None = None
    company_id: str | None = Field(default=None, alias="companyId")
    company_name: str | None = Field(default=None, alias="companyName")
    addresses: list[Address] | None = None
    website: str | None = None
    description: str | None = None
    owner_id: str | None = Field(default=None, alias="ownerId")
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")


class Company(BaseModel):
    """CRM company"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    domain: str | None = None
    website: str | None = None
    industry: str | None = None
    description: str | None = None
    employee_count: int | None = Field(default=None, alias="employeeCount")
    annual_revenue: float | None = Field(default=None, alias="annualRevenue")
    phone: str | None = None
    phones: list[PhoneNumber] | None = None
    addresses: list[Address] | None = None
    owner_id: str | None = Field(default=None, alias="ownerId")
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class CreateCompanyInput(BaseModel):
    """Input for creating a company"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    domain: str | None = None
    website: str | None = None
    industry: str | None = None
    description: str | None = None
    employee_count: int | None = Field(default=None, alias="employeeCount")
    annual_revenue: float | None = Field(default=None, alias="annualRevenue")
    phone: str | None = None
    phones: list[PhoneNumber] | None = None
    addresses: list[Address] | None = None
    owner_id: str | None = Field(default=None, alias="ownerId")
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")


class UpdateCompanyInput(BaseModel):
    """Input for updating a company"""
    model_config = ConfigDict(populate_by_name=True)

    name: str | None = None
    domain: str | None = None
    website: str | None = None
    industry: str | None = None
    description: str | None = None
    employee_count: int | None = Field(default=None, alias="employeeCount")
    annual_revenue: float | None = Field(default=None, alias="annualRevenue")
    phone: str | None = None
    phones: list[PhoneNumber] | None = None
    addresses: list[Address] | None = None
    owner_id: str | None = Field(default=None, alias="ownerId")
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")


DealStatus = Literal["open", "won", "lost"]


class Deal(BaseModel):
    """CRM deal"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    amount: float | None = None
    currency: str | None = None
    stage: str | None = None
    status: DealStatus | None = None
    probability: float | None = None
    expected_close_date: datetime | None = Field(default=None, alias="expectedCloseDate")
    actual_close_date: datetime | None = Field(default=None, alias="actualCloseDate")
    company_id: str | None = Field(default=None, alias="companyId")
    contact_ids: list[str] | None = Field(default=None, alias="contactIds")
    owner_id: str | None = Field(default=None, alias="ownerId")
    description: str | None = None
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class CreateDealInput(BaseModel):
    """Input for creating a deal"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    amount: float | None = None
    currency: str | None = None
    stage: str | None = None
    status: DealStatus | None = None
    probability: float | None = None
    expected_close_date: datetime | None = Field(default=None, alias="expectedCloseDate")
    company_id: str | None = Field(default=None, alias="companyId")
    contact_ids: list[str] | None = Field(default=None, alias="contactIds")
    owner_id: str | None = Field(default=None, alias="ownerId")
    description: str | None = None
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")


class UpdateDealInput(BaseModel):
    """Input for updating a deal"""
    model_config = ConfigDict(populate_by_name=True)

    name: str | None = None
    amount: float | None = None
    currency: str | None = None
    stage: str | None = None
    status: DealStatus | None = None
    probability: float | None = None
    expected_close_date: datetime | None = Field(default=None, alias="expectedCloseDate")
    company_id: str | None = Field(default=None, alias="companyId")
    contact_ids: list[str] | None = Field(default=None, alias="contactIds")
    owner_id: str | None = Field(default=None, alias="ownerId")
    description: str | None = None
    custom_fields: dict[str, Any] | None = Field(default=None, alias="customFields")


# Storage types
PermissionType = Literal["user", "group", "anyone"]
PermissionRole = Literal["owner", "writer", "reader", "commenter"]


class FilePermission(BaseModel):
    """File permission"""
    model_config = ConfigDict(populate_by_name=True)

    type: PermissionType
    role: PermissionRole
    email: str | None = None
    display_name: str | None = Field(default=None, alias="displayName")


class IntegrationFile(BaseModel):
    """File in storage integration"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    mime_type: str | None = Field(default=None, alias="mimeType")
    size: int | None = None
    folder_id: str | None = Field(default=None, alias="folderId")
    path: str | None = None
    download_url: str | None = Field(default=None, alias="downloadUrl")
    web_url: str | None = Field(default=None, alias="webUrl")
    thumbnail_url: str | None = Field(default=None, alias="thumbnailUrl")
    is_folder: bool = Field(alias="isFolder")
    parent_id: str | None = Field(default=None, alias="parentId")
    owner_id: str | None = Field(default=None, alias="ownerId")
    permissions: list[FilePermission] | None = None
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class IntegrationFolder(BaseModel):
    """Folder in storage integration"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    path: str | None = None
    parent_id: str | None = Field(default=None, alias="parentId")
    web_url: str | None = Field(default=None, alias="webUrl")
    item_count: int | None = Field(default=None, alias="itemCount")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class CreateFolderInput(BaseModel):
    """Input for creating a folder"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    parent_id: str | None = Field(default=None, alias="parentId")


class UploadFileInput(BaseModel):
    """Input for uploading a file"""
    model_config = ConfigDict(populate_by_name=True)

    name: str
    mime_type: str = Field(alias="mimeType")
    data: bytes
    folder_id: str | None = Field(default=None, alias="folderId")


# Communication types
ChannelType = Literal["public", "private", "direct", "group"]


class Channel(BaseModel):
    """Communication channel"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    description: str | None = None
    type: ChannelType
    member_count: int | None = Field(default=None, alias="memberCount")
    is_archived: bool | None = Field(default=None, alias="isArchived")
    topic: str | None = None
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


AttachmentType = Literal["file", "image", "video", "link"]


class MessageAttachment(BaseModel):
    """Message attachment"""
    model_config = ConfigDict(populate_by_name=True)

    id: str | None = None
    type: AttachmentType | None = None
    name: str | None = None
    url: str | None = None
    size: int | None = None
    mime_type: str | None = Field(default=None, alias="mimeType")


class MessageReaction(BaseModel):
    """Message reaction"""
    model_config = ConfigDict(populate_by_name=True)

    emoji: str
    count: int
    user_ids: list[str] | None = Field(default=None, alias="userIds")


class Message(BaseModel):
    """Communication message"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    channel_id: str = Field(alias="channelId")
    content: str
    sender_id: str | None = Field(default=None, alias="senderId")
    sender_name: str | None = Field(default=None, alias="senderName")
    thread_id: str | None = Field(default=None, alias="threadId")
    reply_count: int | None = Field(default=None, alias="replyCount")
    is_edited: bool | None = Field(default=None, alias="isEdited")
    attachments: list[MessageAttachment] | None = None
    reactions: list[MessageReaction] | None = None
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class SendMessageInput(BaseModel):
    """Input for sending a message"""
    model_config = ConfigDict(populate_by_name=True)

    channel_id: str = Field(alias="channelId")
    content: str
    thread_id: str | None = Field(default=None, alias="threadId")


UserStatus = Literal["active", "away", "dnd", "offline"]


class CommunicationUser(BaseModel):
    """Communication user"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str | None = None
    username: str | None = None
    display_name: str | None = Field(default=None, alias="displayName")
    email: str | None = None
    avatar_url: str | None = Field(default=None, alias="avatarUrl")
    status: UserStatus | dict[str, Any] | None = None
    is_bot: bool | None = Field(default=None, alias="isBot")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


# Productivity types
DocumentType = Literal["page", "document", "note"]


class Document(BaseModel):
    """Productivity document"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str
    content: str | None = None
    type: DocumentType | None = None
    parent_id: str | None = Field(default=None, alias="parentId")
    web_url: str | None = Field(default=None, alias="webUrl")
    icon_url: str | None = Field(default=None, alias="iconUrl")
    icon_emoji: str | None = Field(default=None, alias="iconEmoji")
    cover_url: str | None = Field(default=None, alias="coverUrl")
    is_archived: bool | None = Field(default=None, alias="isArchived")
    properties: dict[str, Any] | None = None
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class CreateDocumentInput(BaseModel):
    """Input for creating a document"""
    model_config = ConfigDict(populate_by_name=True)

    title: str
    content: str | None = None
    type: DocumentType | None = None
    parent_id: str | None = Field(default=None, alias="parentId")
    icon_emoji: str | None = Field(default=None, alias="iconEmoji")


class UpdateDocumentInput(BaseModel):
    """Input for updating a document"""
    model_config = ConfigDict(populate_by_name=True)

    title: str | None = None
    content: str | None = None
    type: DocumentType | None = None
    parent_id: str | None = Field(default=None, alias="parentId")
    icon_emoji: str | None = Field(default=None, alias="iconEmoji")


ColumnType = Literal[
    "text", "number", "boolean", "date", "datetime", "select", "multiSelect",
    "url", "email", "phone", "formula", "relation", "rollup", "file",
    "person", "status", "checkbox", "unknown"
]


class SelectOption(BaseModel):
    """Select option for table columns"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    color: str | None = None


class TableColumn(BaseModel):
    """Table column"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    type: ColumnType
    description: str | None = None
    options: list[str] | list[SelectOption] | None = None


class Table(BaseModel):
    """Productivity table"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    description: str | None = None
    columns: list[TableColumn]
    web_url: str | None = Field(default=None, alias="webUrl")
    is_archived: bool | None = Field(default=None, alias="isArchived")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class TableRow(BaseModel):
    """Table row"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    table_id: str = Field(alias="tableId")
    cells: dict[str, Any]
    web_url: str | None = Field(default=None, alias="webUrl")
    created_at: datetime | None = Field(default=None, alias="createdAt")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    remote_data: Any | None = Field(default=None, alias="remoteData")


class CreateTableRowInput(BaseModel):
    """Input for creating a table row"""
    model_config = ConfigDict(populate_by_name=True)

    cells: dict[str, Any]


class UpdateTableRowInput(BaseModel):
    """Input for updating a table row"""
    model_config = ConfigDict(populate_by_name=True)

    cells: dict[str, Any]


# Passthrough types
PassthroughMethod = Literal["GET", "POST", "PUT", "PATCH", "DELETE"]


class PassthroughRequest(BaseModel):
    """Passthrough request to provider API"""
    model_config = ConfigDict(populate_by_name=True)

    connection_id: str = Field(alias="connectionId")
    method: PassthroughMethod
    path: str
    body: Any | None = None
    query: dict[str, str] | None = None
    headers: dict[str, str] | None = None


# OAuth & Connection Management types
class InitiateOAuthRequest(BaseModel):
    """Request to initiate OAuth flow"""
    model_config = ConfigDict(populate_by_name=True)

    connector_slug: str = Field(alias="connectorSlug")
    project_id: str | None = Field(default=None, alias="projectId")
    environment: IntegrationEnvironment | None = None
    name: str | None = None
    redirect_url: str = Field(alias="redirectUrl")


class InitiateOAuthResponse(BaseModel):
    """Response from initiating OAuth"""
    model_config = ConfigDict(populate_by_name=True)

    auth_url: str = Field(alias="authUrl")
    connection_id: str = Field(alias="connectionId")
    state: str


class CompleteOAuthRequest(BaseModel):
    """Request to complete OAuth flow"""
    model_config = ConfigDict(populate_by_name=True)

    code: str
    state: str
    redirect_url: str = Field(alias="redirectUrl")


class CompleteOAuthResponse(BaseModel):
    """Response from completing OAuth"""
    model_config = ConfigDict(populate_by_name=True)

    connection_id: str = Field(alias="connectionId")
    status: Literal["connected"]
    external_account_id: str | None = Field(default=None, alias="externalAccountId")
    external_account_name: str | None = Field(default=None, alias="externalAccountName")


class ReconnectConnectionRequest(BaseModel):
    """Request to reconnect a connection"""
    model_config = ConfigDict(populate_by_name=True)

    connection_id: str = Field(alias="connectionId")
    redirect_url: str = Field(alias="redirectUrl")


class ReconnectConnectionResponse(BaseModel):
    """Response from reconnecting"""
    model_config = ConfigDict(populate_by_name=True)

    auth_url: str = Field(alias="authUrl")
    connection_id: str = Field(alias="connectionId")
    state: str


class UpdateConnectionRequest(BaseModel):
    """Request to update a connection"""
    model_config = ConfigDict(populate_by_name=True)

    connection_id: str = Field(alias="connectionId")
    name: str | None = None


class UpdateConnectionResponse(BaseModel):
    """Response from updating a connection"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    status: ConnectionStatus


class IntegrationStatsRequest(BaseModel):
    """Request for integration stats"""
    model_config = ConfigDict(populate_by_name=True)

    environment: IntegrationEnvironment | None = None


class ConnectorBreakdown(BaseModel):
    """Connector breakdown in stats"""
    model_config = ConfigDict(populate_by_name=True)

    connector_slug: str = Field(alias="connectorSlug")
    connector_name: str = Field(alias="connectorName")
    connection_count: int = Field(alias="connectionCount")


class IntegrationStatsResponse(BaseModel):
    """Integration statistics"""
    model_config = ConfigDict(populate_by_name=True)

    total_connections: int = Field(alias="totalConnections")
    active_connections: int = Field(alias="activeConnections")
    error_connections: int = Field(alias="errorConnections")
    total_api_calls: int = Field(alias="totalApiCalls")
    api_calls_last_30_days: int = Field(alias="apiCallsLast30Days")
    connector_breakdown: list[ConnectorBreakdown] = Field(alias="connectorBreakdown")


# Logs types
LogMethod = Literal["GET", "POST", "PUT", "PATCH", "DELETE"]


class ListLogsRequest(BaseModel):
    """Request to list logs"""
    model_config = ConfigDict(populate_by_name=True)

    connection_id: str | None = Field(default=None, alias="connectionId")
    connector_slug: str | None = Field(default=None, alias="connectorSlug")
    status_code: int | None = Field(default=None, alias="statusCode")
    method: LogMethod | None = None
    search: str | None = None
    limit: int | None = None
    cursor: str | None = None


class ApiLog(BaseModel):
    """API log entry"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    connection_id: str = Field(alias="connectionId")
    connection_name: str | None = Field(alias="connectionName")
    connector_slug: str | None = Field(alias="connectorSlug")
    connector_name: str | None = Field(alias="connectorName")
    method: str
    path: str
    model: str | None = None
    operation: str | None = None
    status_code: int = Field(alias="statusCode")
    error_message: str | None = Field(alias="errorMessage")
    request_duration_ms: int = Field(alias="requestDurationMs")
    created_at: datetime = Field(alias="createdAt")


class ListLogsResponse(BaseModel):
    """Response from listing logs"""
    model_config = ConfigDict(populate_by_name=True)

    logs: list[ApiLog]
    has_more: bool = Field(alias="hasMore")
    next_cursor: str | None = Field(default=None, alias="nextCursor")


# Extended connection types
class ConnectorInfo(BaseModel):
    """Connector info in connection details"""
    model_config = ConfigDict(populate_by_name=True)

    slug: str
    name: str
    category: ConnectorCategory
    logo_url: str | None = Field(alias="logoUrl")
    supported_models: list[str] | None = Field(default=None, alias="supportedModels")


class ConnectedByInfo(BaseModel):
    """User who connected"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str | None = None
    email: str


class ConnectionDetails(BaseModel):
    """Detailed connection information"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    name: str
    status: ConnectionStatus
    environment: IntegrationEnvironment
    connector: ConnectorInfo | None = None
    external_account_id: str | None = Field(alias="externalAccountId")
    external_account_name: str | None = Field(alias="externalAccountName")
    connected_by: ConnectedByInfo | None = Field(alias="connectedBy")
    connected_at: datetime | None = Field(alias="connectedAt")
    last_used_at: datetime | None = Field(alias="lastUsedAt")
    error_message: str | None = Field(alias="errorMessage")
    last_error_at: datetime | None = Field(alias="lastErrorAt")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime | None = Field(alias="updatedAt")


class ListConnectionsRequest(BaseModel):
    """Request to list connections"""
    model_config = ConfigDict(populate_by_name=True)

    project_id: str | None = Field(default=None, alias="projectId")
    environment: IntegrationEnvironment | None = None
    connector_slug: str | None = Field(default=None, alias="connectorSlug")
    status: ConnectionStatus | None = None
    limit: int | None = None


class ListConnectionsResponse(BaseModel):
    """Response from listing connections"""
    model_config = ConfigDict(populate_by_name=True)

    connections: list[ConnectionDetails]
    has_more: bool = Field(alias="hasMore")
    next_cursor: str | None = Field(default=None, alias="nextCursor")
