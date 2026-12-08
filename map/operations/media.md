<!-- Generated file — do not edit; regenerated with the SDK. -->

# Media — operations

Accessor: `client.media` · Source: `amazon_connect/apis/media.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.media.delete_workspace_media

- **Route**: `DELETE /workspaces/{InstanceId}/{WorkspaceId}/media`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_workspace_media(instance_id: str, workspace_id: str, media_type: MediaTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`, `media_type`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `media_type` — query `mediaType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWorkspaceMediaErrorBody]`
- **Error**: `DeleteWorkspaceMediaErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MediaTypeOrStr` | `amazon_connect/models/enums/media_type.py` |
| `DeleteWorkspaceMediaErrorBody` | `amazon_connect/errors/delete_workspace_media_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.media.import_workspace_media

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/media`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_workspace_media(instance_id: str, workspace_id: str, *, body: WorkspacesMediaRequest | WorkspacesMediaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ImportWorkspaceMediaErrorBody]`
- **Error**: `ImportWorkspaceMediaErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesMediaRequest` | `amazon_connect/models/workspaces_media_request.py` |
| `WorkspacesMediaRequestDict` | `amazon_connect/models/workspaces_media_request.py` |
| `ImportWorkspaceMediaErrorBody` | `amazon_connect/errors/import_workspace_media_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.media.list_workspace_media

- **Route**: `GET /workspaces/{InstanceId}/{WorkspaceId}/media`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_workspace_media(instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId`
- **Returns (parsed)**: `ListWorkspaceMediaResponse`
- **Returns (raw)**: `ApiResult[ListWorkspaceMediaResponse, ListWorkspaceMediaErrorBody]`
- **Error**: `ListWorkspaceMediaErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkspaceMediaResponse` | `amazon_connect/models/list_workspace_media_response.py` |
| `ListWorkspaceMediaErrorBody` | `amazon_connect/errors/list_workspace_media_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

