<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workspaces — operations

Accessor: `client.workspaces` · Source: `amazon_connect/apis/workspaces.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workspaces.create_workspace

- **Route**: `PUT /workspaces/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_workspace(instance_id: str, *, body: WorkspacesRequest | WorkspacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]`
- **Error**: `CreateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesRequest` | `amazon_connect/models/workspaces_request.py` |
| `WorkspacesRequestDict` | `amazon_connect/models/workspaces_request.py` |
| `CreateWorkspaceResponse` | `amazon_connect/models/create_workspace_response.py` |
| `CreateWorkspaceErrorBody` | `amazon_connect/errors/create_workspace_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.workspaces.delete_workspace

- **Route**: `DELETE /workspaces/{InstanceId}/{WorkspaceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_workspace(instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWorkspaceErrorBody]`
- **Error**: `DeleteWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspaceErrorBody` | `amazon_connect/errors/delete_workspace_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.workspaces.describe_workspace

- **Route**: `GET /workspaces/{InstanceId}/{WorkspaceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_workspace(instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId`
- **Returns (parsed)**: `DescribeWorkspaceResponse`
- **Returns (raw)**: `ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]`
- **Error**: `DescribeWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeWorkspaceResponse` | `amazon_connect/models/describe_workspace_response.py` |
| `DescribeWorkspaceErrorBody` | `amazon_connect/errors/describe_workspace_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.workspaces.list_workspaces

- **Route**: `GET /workspaces/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_workspaces(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWorkspacesResponse`
- **Returns (raw)**: `ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]`
- **Error**: `ListWorkspacesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWorkspacesResponse` | `amazon_connect/models/list_workspaces_response.py` |
| `ListWorkspacesErrorBody` | `amazon_connect/errors/list_workspaces_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

