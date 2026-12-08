<!-- Generated file — do not edit; regenerated with the SDK. -->

# Pages — operations

Accessor: `client.pages` · Source: `amazon_connect/apis/pages.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pages.create_workspace_page

- **Route**: `PUT /workspaces/{InstanceId}/{WorkspaceId}/pages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_workspace_page(instance_id: str, workspace_id: str, *, body: WorkspacesPagesRequest | WorkspacesPagesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateWorkspacePageErrorBody]`
- **Error**: `CreateWorkspacePageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesPagesRequest` | `amazon_connect/models/workspaces_pages_request.py` |
| `WorkspacesPagesRequestDict` | `amazon_connect/models/workspaces_pages_request.py` |
| `CreateWorkspacePageErrorBody` | `amazon_connect/errors/create_workspace_page_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.pages.delete_workspace_page

- **Route**: `DELETE /workspaces/{InstanceId}/{WorkspaceId}/pages/{Page}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_workspace_page(instance_id: str, workspace_id: str, page: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`, `page`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `page` — path `Page`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWorkspacePageErrorBody]`
- **Error**: `DeleteWorkspacePageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspacePageErrorBody` | `amazon_connect/errors/delete_workspace_page_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.pages.list_workspace_pages

- **Route**: `GET /workspaces/{InstanceId}/{WorkspaceId}/pages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_workspace_pages(instance_id: str, workspace_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWorkspacePagesResponse`
- **Returns (raw)**: `ApiResult[ListWorkspacePagesResponse, ListWorkspacePagesErrorBody]`
- **Error**: `ListWorkspacePagesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkspacePagesResponse` | `amazon_connect/models/list_workspace_pages_response.py` |
| `ListWorkspacePagesErrorBody` | `amazon_connect/errors/list_workspace_pages_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.pages.update_workspace_page

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/pages/{Page}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_workspace_page(instance_id: str, workspace_id: str, page: str, *, body: WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`, `page`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `page` — path `Page` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWorkspacePageErrorBody]`
- **Error**: `UpdateWorkspacePageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesPagesPageRequest` | `amazon_connect/models/workspaces_pages_page_request.py` |
| `WorkspacesPagesPageRequestDict` | `amazon_connect/models/workspaces_pages_page_request.py` |
| `UpdateWorkspacePageErrorBody` | `amazon_connect/errors/update_workspace_page_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

