"""
Stack0 Integrations Client
Unified API for third-party integrations
"""

from __future__ import annotations

import base64
from typing import TYPE_CHECKING, Any

from .types import (
    ApiLog,
    Channel,
    CommunicationUser,
    Company,
    CompleteOAuthRequest,
    CompleteOAuthResponse,
    ConnectionDetails,
    Connector,
    ConnectorCategory,
    Contact,
    CreateCompanyInput,
    CreateContactInput,
    CreateDealInput,
    CreateDocumentInput,
    CreateFolderInput,
    CreateTableRowInput,
    Deal,
    Document,
    InitiateOAuthRequest,
    InitiateOAuthResponse,
    IntegrationFile,
    IntegrationFolder,
    IntegrationStatsRequest,
    IntegrationStatsResponse,
    ListConnectionsRequest,
    ListConnectionsResponse,
    ListLogsRequest,
    ListLogsResponse,
    ListOptions,
    Message,
    PassthroughRequest,
    ReconnectConnectionRequest,
    ReconnectConnectionResponse,
    SendMessageInput,
    Table,
    TableRow,
    UpdateCompanyInput,
    UpdateConnectionRequest,
    UpdateConnectionResponse,
    UpdateContactInput,
    UpdateDealInput,
    UpdateDocumentInput,
    UpdateTableRowInput,
    UploadFileInput,
)

if TYPE_CHECKING:
    from .._client.http import AsyncHTTPClient, HTTPClient


class CRM:
    """CRM operations client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list_contacts(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List contacts"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")
            if options.sort_by:
                params.append(f"sortBy={options.sort_by}")
            if options.sort_order:
                params.append(f"sortOrder={options.sort_order}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/crm/contacts?{query}")
        return data

    def get_contact(self, connection_id: str, contact_id: str) -> Contact:
        """Get a contact by ID"""
        data = self._http.get(f"/integrations/crm/contacts/{contact_id}?connectionId={connection_id}")
        return Contact.model_validate(data)

    def create_contact(self, connection_id: str, input_data: CreateContactInput) -> Contact:
        """Create a contact"""
        data = self._http.post("/integrations/crm/contacts", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Contact.model_validate(data)

    def update_contact(self, connection_id: str, contact_id: str, input_data: UpdateContactInput) -> Contact:
        """Update a contact"""
        data = self._http.patch(f"/integrations/crm/contacts/{contact_id}", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Contact.model_validate(data)

    def delete_contact(self, connection_id: str, contact_id: str) -> dict[str, bool]:
        """Delete a contact"""
        return self._http.delete(f"/integrations/crm/contacts/{contact_id}?connectionId={connection_id}")

    def list_companies(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List companies"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")
            if options.sort_by:
                params.append(f"sortBy={options.sort_by}")
            if options.sort_order:
                params.append(f"sortOrder={options.sort_order}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/crm/companies?{query}")
        return data

    def get_company(self, connection_id: str, company_id: str) -> Company:
        """Get a company by ID"""
        data = self._http.get(f"/integrations/crm/companies/{company_id}?connectionId={connection_id}")
        return Company.model_validate(data)

    def create_company(self, connection_id: str, input_data: CreateCompanyInput) -> Company:
        """Create a company"""
        data = self._http.post("/integrations/crm/companies", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Company.model_validate(data)

    def update_company(self, connection_id: str, company_id: str, input_data: UpdateCompanyInput) -> Company:
        """Update a company"""
        data = self._http.patch(f"/integrations/crm/companies/{company_id}", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Company.model_validate(data)

    def delete_company(self, connection_id: str, company_id: str) -> dict[str, bool]:
        """Delete a company"""
        return self._http.delete(f"/integrations/crm/companies/{company_id}?connectionId={connection_id}")

    def list_deals(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List deals"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")
            if options.sort_by:
                params.append(f"sortBy={options.sort_by}")
            if options.sort_order:
                params.append(f"sortOrder={options.sort_order}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/crm/deals?{query}")
        return data

    def get_deal(self, connection_id: str, deal_id: str) -> Deal:
        """Get a deal by ID"""
        data = self._http.get(f"/integrations/crm/deals/{deal_id}?connectionId={connection_id}")
        return Deal.model_validate(data)

    def create_deal(self, connection_id: str, input_data: CreateDealInput) -> Deal:
        """Create a deal"""
        data = self._http.post("/integrations/crm/deals", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Deal.model_validate(data)

    def update_deal(self, connection_id: str, deal_id: str, input_data: UpdateDealInput) -> Deal:
        """Update a deal"""
        data = self._http.patch(f"/integrations/crm/deals/{deal_id}", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Deal.model_validate(data)

    def delete_deal(self, connection_id: str, deal_id: str) -> dict[str, bool]:
        """Delete a deal"""
        return self._http.delete(f"/integrations/crm/deals/{deal_id}?connectionId={connection_id}")


class Storage:
    """Storage operations client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list_files(
        self,
        connection_id: str,
        folder_id: str | None = None,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List files"""
        params = [f"connectionId={connection_id}"]
        if folder_id:
            params.append(f"folderId={folder_id}")
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/storage/files?{query}")
        return data

    def get_file(self, connection_id: str, file_id: str) -> IntegrationFile:
        """Get a file by ID"""
        data = self._http.get(f"/integrations/storage/files/{file_id}?connectionId={connection_id}")
        return IntegrationFile.model_validate(data)

    def upload_file(self, connection_id: str, input_data: UploadFileInput) -> IntegrationFile:
        """Upload a file"""
        base64_data = base64.b64encode(input_data.data).decode("utf-8")
        data = self._http.post("/integrations/storage/files", {
            "connectionId": connection_id,
            "name": input_data.name,
            "mimeType": input_data.mime_type,
            "data": base64_data,
            "folderId": input_data.folder_id,
        })
        return IntegrationFile.model_validate(data)

    def delete_file(self, connection_id: str, file_id: str) -> dict[str, bool]:
        """Delete a file"""
        return self._http.delete(f"/integrations/storage/files/{file_id}?connectionId={connection_id}")

    def download_file(self, connection_id: str, file_id: str) -> dict[str, Any]:
        """Download a file"""
        response = self._http.get(f"/integrations/storage/files/{file_id}/download?connectionId={connection_id}")
        if "data" in response:
            response["data"] = base64.b64decode(response["data"])
        return response

    def list_folders(
        self,
        connection_id: str,
        parent_id: str | None = None,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List folders"""
        params = [f"connectionId={connection_id}"]
        if parent_id:
            params.append(f"parentId={parent_id}")
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/storage/folders?{query}")
        return data

    def get_folder(self, connection_id: str, folder_id: str) -> IntegrationFolder:
        """Get a folder by ID"""
        data = self._http.get(f"/integrations/storage/folders/{folder_id}?connectionId={connection_id}")
        return IntegrationFolder.model_validate(data)

    def create_folder(self, connection_id: str, input_data: CreateFolderInput) -> IntegrationFolder:
        """Create a folder"""
        data = self._http.post("/integrations/storage/folders", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return IntegrationFolder.model_validate(data)

    def delete_folder(self, connection_id: str, folder_id: str) -> dict[str, bool]:
        """Delete a folder"""
        return self._http.delete(f"/integrations/storage/folders/{folder_id}?connectionId={connection_id}")


class Communication:
    """Communication operations client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list_channels(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List channels"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/communication/channels?{query}")
        return data

    def get_channel(self, connection_id: str, channel_id: str) -> Channel:
        """Get a channel by ID"""
        data = self._http.get(f"/integrations/communication/channels/{channel_id}?connectionId={connection_id}")
        return Channel.model_validate(data)

    def list_messages(
        self,
        connection_id: str,
        channel_id: str,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List messages in a channel"""
        params = [f"connectionId={connection_id}", f"channelId={channel_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/communication/messages?{query}")
        return data

    def send_message(self, connection_id: str, input_data: SendMessageInput) -> Message:
        """Send a message"""
        data = self._http.post("/integrations/communication/messages", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Message.model_validate(data)

    def list_users(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List users"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/communication/users?{query}")
        return data


class Productivity:
    """Productivity operations client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    def list_documents(
        self,
        connection_id: str,
        parent_id: str | None = None,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List documents"""
        params = [f"connectionId={connection_id}"]
        if parent_id:
            params.append(f"parentId={parent_id}")
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/productivity/documents?{query}")
        return data

    def get_document(self, connection_id: str, document_id: str) -> Document:
        """Get a document by ID"""
        data = self._http.get(f"/integrations/productivity/documents/{document_id}?connectionId={connection_id}")
        return Document.model_validate(data)

    def create_document(self, connection_id: str, input_data: CreateDocumentInput) -> Document:
        """Create a document"""
        data = self._http.post("/integrations/productivity/documents", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Document.model_validate(data)

    def update_document(self, connection_id: str, document_id: str, input_data: UpdateDocumentInput) -> Document:
        """Update a document"""
        data = self._http.patch(f"/integrations/productivity/documents/{document_id}", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Document.model_validate(data)

    def list_tables(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List tables"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/productivity/tables?{query}")
        return data

    def get_table(self, connection_id: str, table_id: str) -> Table:
        """Get a table by ID"""
        data = self._http.get(f"/integrations/productivity/tables/{table_id}?connectionId={connection_id}")
        return Table.model_validate(data)

    def list_table_rows(
        self,
        connection_id: str,
        table_id: str,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List table rows"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        data = self._http.get(f"/integrations/productivity/tables/{table_id}/rows?{query}")
        return data

    def get_table_row(self, connection_id: str, table_id: str, row_id: str) -> TableRow:
        """Get a table row by ID"""
        data = self._http.get(
            f"/integrations/productivity/tables/{table_id}/rows/{row_id}?connectionId={connection_id}"
        )
        return TableRow.model_validate(data)

    def create_table_row(self, connection_id: str, table_id: str, input_data: CreateTableRowInput) -> TableRow:
        """Create a table row"""
        data = self._http.post(f"/integrations/productivity/tables/{table_id}/rows", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return TableRow.model_validate(data)

    def update_table_row(
        self,
        connection_id: str,
        table_id: str,
        row_id: str,
        input_data: UpdateTableRowInput,
    ) -> TableRow:
        """Update a table row"""
        data = self._http.patch(f"/integrations/productivity/tables/{table_id}/rows/{row_id}", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return TableRow.model_validate(data)

    def delete_table_row(self, connection_id: str, table_id: str, row_id: str) -> dict[str, bool]:
        """Delete a table row"""
        return self._http.delete(
            f"/integrations/productivity/tables/{table_id}/rows/{row_id}?connectionId={connection_id}"
        )


class Integrations:
    """Stack0 Integrations SDK Client"""

    def __init__(self, http: HTTPClient) -> None:
        self._http = http
        self.crm = CRM(http)
        self.storage = Storage(http)
        self.communication = Communication(http)
        self.productivity = Productivity(http)

    # Connectors
    def list_connectors(self, category: ConnectorCategory | None = None) -> list[Connector]:
        """List all available connectors"""
        params = f"?category={category}" if category else ""
        data = self._http.get(f"/integrations/connectors{params}")
        return [Connector.model_validate(c) for c in data]

    def get_connector(self, slug: str) -> Connector:
        """Get a specific connector"""
        data = self._http.get(f"/integrations/connectors/{slug}")
        return Connector.model_validate(data)

    # Connections
    def list_connections(self, request: ListConnectionsRequest | None = None) -> ListConnectionsResponse:
        """List all connections"""
        params: list[str] = []
        if request:
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.connector_slug:
                params.append(f"connectorSlug={request.connector_slug}")
            if request.status:
                params.append(f"status={request.status}")
            if request.limit:
                params.append(f"limit={request.limit}")

        query = "&".join(params)
        path = f"/integrations/connections{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListConnectionsResponse.model_validate(data)

    def get_connection(self, connection_id: str) -> ConnectionDetails:
        """Get a specific connection"""
        data = self._http.get(f"/integrations/connections/{connection_id}")
        return ConnectionDetails.model_validate(data)

    def initiate_oauth(self, request: InitiateOAuthRequest) -> InitiateOAuthResponse:
        """Initiate OAuth flow for a connector"""
        data = self._http.post(
            "/integrations/connections/oauth/initiate",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return InitiateOAuthResponse.model_validate(data)

    def complete_oauth(self, request: CompleteOAuthRequest) -> CompleteOAuthResponse:
        """Complete OAuth flow with callback data"""
        data = self._http.post(
            "/integrations/connections/oauth/callback",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return CompleteOAuthResponse.model_validate(data)

    def update_connection(self, request: UpdateConnectionRequest) -> UpdateConnectionResponse:
        """Update a connection"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"connection_id"})
        data = self._http.patch(f"/integrations/connections/{request.connection_id}", body)
        return UpdateConnectionResponse.model_validate(data)

    def delete_connection(self, connection_id: str) -> dict[str, bool]:
        """Delete a connection"""
        return self._http.delete(f"/integrations/connections/{connection_id}")

    def reconnect_connection(self, request: ReconnectConnectionRequest) -> ReconnectConnectionResponse:
        """Reconnect an expired or errored connection"""
        data = self._http.post(
            f"/integrations/connections/{request.connection_id}/reconnect",
            {"redirectUrl": request.redirect_url},
        )
        return ReconnectConnectionResponse.model_validate(data)

    def get_stats(self, request: IntegrationStatsRequest | None = None) -> IntegrationStatsResponse:
        """Get integration statistics"""
        params: list[str] = []
        if request and request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        path = f"/integrations/connections/stats{'?' + query if query else ''}"
        data = self._http.get(path)
        return IntegrationStatsResponse.model_validate(data)

    # Logs
    def list_logs(self, request: ListLogsRequest | None = None) -> ListLogsResponse:
        """List API logs"""
        params: list[str] = []
        if request:
            if request.connection_id:
                params.append(f"connectionId={request.connection_id}")
            if request.connector_slug:
                params.append(f"connectorSlug={request.connector_slug}")
            if request.status_code:
                params.append(f"statusCode={request.status_code}")
            if request.method:
                params.append(f"method={request.method}")
            if request.search:
                params.append(f"search={request.search}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/integrations/logs{'?' + query if query else ''}"
        data = self._http.get(path)
        return ListLogsResponse.model_validate(data)

    # Passthrough
    def passthrough(self, request: PassthroughRequest) -> Any:
        """Make a raw passthrough request to the provider API"""
        return self._http.post(
            "/integrations/passthrough",
            request.model_dump(by_alias=True, exclude_none=True),
        )


# Async versions
class AsyncCRM:
    """Async CRM operations client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list_contacts(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List contacts"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")
            if options.sort_by:
                params.append(f"sortBy={options.sort_by}")
            if options.sort_order:
                params.append(f"sortOrder={options.sort_order}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/crm/contacts?{query}")

    async def get_contact(self, connection_id: str, contact_id: str) -> Contact:
        """Get a contact by ID"""
        data = await self._http.get(f"/integrations/crm/contacts/{contact_id}?connectionId={connection_id}")
        return Contact.model_validate(data)

    async def create_contact(self, connection_id: str, input_data: CreateContactInput) -> Contact:
        """Create a contact"""
        data = await self._http.post("/integrations/crm/contacts", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Contact.model_validate(data)

    async def update_contact(self, connection_id: str, contact_id: str, input_data: UpdateContactInput) -> Contact:
        """Update a contact"""
        data = await self._http.patch(f"/integrations/crm/contacts/{contact_id}", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Contact.model_validate(data)

    async def delete_contact(self, connection_id: str, contact_id: str) -> dict[str, bool]:
        """Delete a contact"""
        return await self._http.delete(f"/integrations/crm/contacts/{contact_id}?connectionId={connection_id}")

    async def list_companies(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List companies"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/crm/companies?{query}")

    async def get_company(self, connection_id: str, company_id: str) -> Company:
        """Get a company by ID"""
        data = await self._http.get(f"/integrations/crm/companies/{company_id}?connectionId={connection_id}")
        return Company.model_validate(data)

    async def create_company(self, connection_id: str, input_data: CreateCompanyInput) -> Company:
        """Create a company"""
        data = await self._http.post("/integrations/crm/companies", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Company.model_validate(data)

    async def update_company(self, connection_id: str, company_id: str, input_data: UpdateCompanyInput) -> Company:
        """Update a company"""
        data = await self._http.patch(f"/integrations/crm/companies/{company_id}", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Company.model_validate(data)

    async def delete_company(self, connection_id: str, company_id: str) -> dict[str, bool]:
        """Delete a company"""
        return await self._http.delete(f"/integrations/crm/companies/{company_id}?connectionId={connection_id}")

    async def list_deals(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List deals"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/crm/deals?{query}")

    async def get_deal(self, connection_id: str, deal_id: str) -> Deal:
        """Get a deal by ID"""
        data = await self._http.get(f"/integrations/crm/deals/{deal_id}?connectionId={connection_id}")
        return Deal.model_validate(data)

    async def create_deal(self, connection_id: str, input_data: CreateDealInput) -> Deal:
        """Create a deal"""
        data = await self._http.post("/integrations/crm/deals", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Deal.model_validate(data)

    async def update_deal(self, connection_id: str, deal_id: str, input_data: UpdateDealInput) -> Deal:
        """Update a deal"""
        data = await self._http.patch(f"/integrations/crm/deals/{deal_id}", {
            "connectionId": connection_id,
            "data": input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Deal.model_validate(data)

    async def delete_deal(self, connection_id: str, deal_id: str) -> dict[str, bool]:
        """Delete a deal"""
        return await self._http.delete(f"/integrations/crm/deals/{deal_id}?connectionId={connection_id}")


class AsyncStorage:
    """Async Storage operations client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list_files(
        self,
        connection_id: str,
        folder_id: str | None = None,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List files"""
        params = [f"connectionId={connection_id}"]
        if folder_id:
            params.append(f"folderId={folder_id}")
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/storage/files?{query}")

    async def get_file(self, connection_id: str, file_id: str) -> IntegrationFile:
        """Get a file by ID"""
        data = await self._http.get(f"/integrations/storage/files/{file_id}?connectionId={connection_id}")
        return IntegrationFile.model_validate(data)

    async def upload_file(self, connection_id: str, input_data: UploadFileInput) -> IntegrationFile:
        """Upload a file"""
        base64_data = base64.b64encode(input_data.data).decode("utf-8")
        data = await self._http.post("/integrations/storage/files", {
            "connectionId": connection_id,
            "name": input_data.name,
            "mimeType": input_data.mime_type,
            "data": base64_data,
            "folderId": input_data.folder_id,
        })
        return IntegrationFile.model_validate(data)

    async def delete_file(self, connection_id: str, file_id: str) -> dict[str, bool]:
        """Delete a file"""
        return await self._http.delete(f"/integrations/storage/files/{file_id}?connectionId={connection_id}")

    async def list_folders(
        self,
        connection_id: str,
        parent_id: str | None = None,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List folders"""
        params = [f"connectionId={connection_id}"]
        if parent_id:
            params.append(f"parentId={parent_id}")
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/storage/folders?{query}")

    async def get_folder(self, connection_id: str, folder_id: str) -> IntegrationFolder:
        """Get a folder by ID"""
        data = await self._http.get(f"/integrations/storage/folders/{folder_id}?connectionId={connection_id}")
        return IntegrationFolder.model_validate(data)

    async def create_folder(self, connection_id: str, input_data: CreateFolderInput) -> IntegrationFolder:
        """Create a folder"""
        data = await self._http.post("/integrations/storage/folders", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return IntegrationFolder.model_validate(data)

    async def delete_folder(self, connection_id: str, folder_id: str) -> dict[str, bool]:
        """Delete a folder"""
        return await self._http.delete(f"/integrations/storage/folders/{folder_id}?connectionId={connection_id}")


class AsyncCommunication:
    """Async Communication operations client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list_channels(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List channels"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/communication/channels?{query}")

    async def get_channel(self, connection_id: str, channel_id: str) -> Channel:
        """Get a channel by ID"""
        data = await self._http.get(
            f"/integrations/communication/channels/{channel_id}?connectionId={connection_id}"
        )
        return Channel.model_validate(data)

    async def list_messages(
        self,
        connection_id: str,
        channel_id: str,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List messages in a channel"""
        params = [f"connectionId={connection_id}", f"channelId={channel_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/communication/messages?{query}")

    async def send_message(self, connection_id: str, input_data: SendMessageInput) -> Message:
        """Send a message"""
        data = await self._http.post("/integrations/communication/messages", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Message.model_validate(data)

    async def list_users(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List users"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/communication/users?{query}")


class AsyncProductivity:
    """Async Productivity operations client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http

    async def list_documents(
        self,
        connection_id: str,
        parent_id: str | None = None,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List documents"""
        params = [f"connectionId={connection_id}"]
        if parent_id:
            params.append(f"parentId={parent_id}")
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/productivity/documents?{query}")

    async def get_document(self, connection_id: str, document_id: str) -> Document:
        """Get a document by ID"""
        data = await self._http.get(
            f"/integrations/productivity/documents/{document_id}?connectionId={connection_id}"
        )
        return Document.model_validate(data)

    async def create_document(self, connection_id: str, input_data: CreateDocumentInput) -> Document:
        """Create a document"""
        data = await self._http.post("/integrations/productivity/documents", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Document.model_validate(data)

    async def update_document(
        self,
        connection_id: str,
        document_id: str,
        input_data: UpdateDocumentInput,
    ) -> Document:
        """Update a document"""
        data = await self._http.patch(f"/integrations/productivity/documents/{document_id}", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return Document.model_validate(data)

    async def list_tables(self, connection_id: str, options: ListOptions | None = None) -> dict[str, Any]:
        """List tables"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/productivity/tables?{query}")

    async def get_table(self, connection_id: str, table_id: str) -> Table:
        """Get a table by ID"""
        data = await self._http.get(f"/integrations/productivity/tables/{table_id}?connectionId={connection_id}")
        return Table.model_validate(data)

    async def list_table_rows(
        self,
        connection_id: str,
        table_id: str,
        options: ListOptions | None = None,
    ) -> dict[str, Any]:
        """List table rows"""
        params = [f"connectionId={connection_id}"]
        if options:
            if options.cursor:
                params.append(f"cursor={options.cursor}")
            if options.limit:
                params.append(f"limit={options.limit}")

        query = "&".join(params)
        return await self._http.get(f"/integrations/productivity/tables/{table_id}/rows?{query}")

    async def get_table_row(self, connection_id: str, table_id: str, row_id: str) -> TableRow:
        """Get a table row by ID"""
        data = await self._http.get(
            f"/integrations/productivity/tables/{table_id}/rows/{row_id}?connectionId={connection_id}"
        )
        return TableRow.model_validate(data)

    async def create_table_row(
        self,
        connection_id: str,
        table_id: str,
        input_data: CreateTableRowInput,
    ) -> TableRow:
        """Create a table row"""
        data = await self._http.post(f"/integrations/productivity/tables/{table_id}/rows", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return TableRow.model_validate(data)

    async def update_table_row(
        self,
        connection_id: str,
        table_id: str,
        row_id: str,
        input_data: UpdateTableRowInput,
    ) -> TableRow:
        """Update a table row"""
        data = await self._http.patch(f"/integrations/productivity/tables/{table_id}/rows/{row_id}", {
            "connectionId": connection_id,
            **input_data.model_dump(by_alias=True, exclude_none=True),
        })
        return TableRow.model_validate(data)

    async def delete_table_row(self, connection_id: str, table_id: str, row_id: str) -> dict[str, bool]:
        """Delete a table row"""
        return await self._http.delete(
            f"/integrations/productivity/tables/{table_id}/rows/{row_id}?connectionId={connection_id}"
        )


class AsyncIntegrations:
    """Async Stack0 Integrations SDK Client"""

    def __init__(self, http: AsyncHTTPClient) -> None:
        self._http = http
        self.crm = AsyncCRM(http)
        self.storage = AsyncStorage(http)
        self.communication = AsyncCommunication(http)
        self.productivity = AsyncProductivity(http)

    # Connectors
    async def list_connectors(self, category: ConnectorCategory | None = None) -> list[Connector]:
        """List all available connectors"""
        params = f"?category={category}" if category else ""
        data = await self._http.get(f"/integrations/connectors{params}")
        return [Connector.model_validate(c) for c in data]

    async def get_connector(self, slug: str) -> Connector:
        """Get a specific connector"""
        data = await self._http.get(f"/integrations/connectors/{slug}")
        return Connector.model_validate(data)

    # Connections
    async def list_connections(self, request: ListConnectionsRequest | None = None) -> ListConnectionsResponse:
        """List all connections"""
        params: list[str] = []
        if request:
            if request.project_id:
                params.append(f"projectId={request.project_id}")
            if request.environment:
                params.append(f"environment={request.environment}")
            if request.connector_slug:
                params.append(f"connectorSlug={request.connector_slug}")
            if request.status:
                params.append(f"status={request.status}")
            if request.limit:
                params.append(f"limit={request.limit}")

        query = "&".join(params)
        path = f"/integrations/connections{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListConnectionsResponse.model_validate(data)

    async def get_connection(self, connection_id: str) -> ConnectionDetails:
        """Get a specific connection"""
        data = await self._http.get(f"/integrations/connections/{connection_id}")
        return ConnectionDetails.model_validate(data)

    async def initiate_oauth(self, request: InitiateOAuthRequest) -> InitiateOAuthResponse:
        """Initiate OAuth flow for a connector"""
        data = await self._http.post(
            "/integrations/connections/oauth/initiate",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return InitiateOAuthResponse.model_validate(data)

    async def complete_oauth(self, request: CompleteOAuthRequest) -> CompleteOAuthResponse:
        """Complete OAuth flow with callback data"""
        data = await self._http.post(
            "/integrations/connections/oauth/callback",
            request.model_dump(by_alias=True, exclude_none=True),
        )
        return CompleteOAuthResponse.model_validate(data)

    async def update_connection(self, request: UpdateConnectionRequest) -> UpdateConnectionResponse:
        """Update a connection"""
        body = request.model_dump(by_alias=True, exclude_none=True, exclude={"connection_id"})
        data = await self._http.patch(f"/integrations/connections/{request.connection_id}", body)
        return UpdateConnectionResponse.model_validate(data)

    async def delete_connection(self, connection_id: str) -> dict[str, bool]:
        """Delete a connection"""
        return await self._http.delete(f"/integrations/connections/{connection_id}")

    async def reconnect_connection(self, request: ReconnectConnectionRequest) -> ReconnectConnectionResponse:
        """Reconnect an expired or errored connection"""
        data = await self._http.post(
            f"/integrations/connections/{request.connection_id}/reconnect",
            {"redirectUrl": request.redirect_url},
        )
        return ReconnectConnectionResponse.model_validate(data)

    async def get_stats(self, request: IntegrationStatsRequest | None = None) -> IntegrationStatsResponse:
        """Get integration statistics"""
        params: list[str] = []
        if request and request.environment:
            params.append(f"environment={request.environment}")

        query = "&".join(params)
        path = f"/integrations/connections/stats{'?' + query if query else ''}"
        data = await self._http.get(path)
        return IntegrationStatsResponse.model_validate(data)

    # Logs
    async def list_logs(self, request: ListLogsRequest | None = None) -> ListLogsResponse:
        """List API logs"""
        params: list[str] = []
        if request:
            if request.connection_id:
                params.append(f"connectionId={request.connection_id}")
            if request.connector_slug:
                params.append(f"connectorSlug={request.connector_slug}")
            if request.status_code:
                params.append(f"statusCode={request.status_code}")
            if request.method:
                params.append(f"method={request.method}")
            if request.search:
                params.append(f"search={request.search}")
            if request.limit:
                params.append(f"limit={request.limit}")
            if request.cursor:
                params.append(f"cursor={request.cursor}")

        query = "&".join(params)
        path = f"/integrations/logs{'?' + query if query else ''}"
        data = await self._http.get(path)
        return ListLogsResponse.model_validate(data)

    # Passthrough
    async def passthrough(self, request: PassthroughRequest) -> Any:
        """Make a raw passthrough request to the provider API"""
        return await self._http.post(
            "/integrations/passthrough",
            request.model_dump(by_alias=True, exclude_none=True),
        )
