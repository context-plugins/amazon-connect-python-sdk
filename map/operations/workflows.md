<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workflows — operations

Accessor: `client.workflows` · Source: `amazon_connect/apis/workflows.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workflows.create_integration_workflow

- **Route**: `POST /domains/{DomainName}/workflows/integrations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_integration_workflow(domain_name: str, *, body: DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CreateIntegrationWorkflowResponse`
- **Returns (raw)**: `ApiResult[CreateIntegrationWorkflowResponse, CreateIntegrationWorkflowErrorBody]`
- **Error**: `CreateIntegrationWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsWorkflowsIntegrationsRequest` | `amazon_connect/models/domains_workflows_integrations_request.py` |
| `DomainsWorkflowsIntegrationsRequestDict` | `amazon_connect/models/domains_workflows_integrations_request.py` |
| `CreateIntegrationWorkflowResponse` | `amazon_connect/models/create_integration_workflow_response.py` |
| `CreateIntegrationWorkflowErrorBody` | `amazon_connect/errors/create_integration_workflow_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.workflows.delete_workflow

- **Route**: `DELETE /domains/{DomainName}/workflows/{WorkflowId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_workflow(domain_name: str, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `workflow_id`
- **Params**: `domain_name` — path `DomainName` · `workflow_id` — path `WorkflowId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWorkflowErrorBody]`
- **Error**: `DeleteWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkflowErrorBody` | `amazon_connect/errors/delete_workflow_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.workflows.get_workflow

- **Route**: `GET /domains/{DomainName}/workflows/{WorkflowId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_workflow(domain_name: str, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `workflow_id`
- **Params**: `domain_name` — path `DomainName` · `workflow_id` — path `WorkflowId`
- **Returns (parsed)**: `GetWorkflowResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]`
- **Error**: `GetWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowResponse` | `amazon_connect/models/get_workflow_response.py` |
| `GetWorkflowErrorBody` | `amazon_connect/errors/get_workflow_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.workflows.list_workflows

- **Route**: `POST /domains/{DomainName}/workflows`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_workflows(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, body: DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results` · `body` — JSON body
- **Returns (parsed)**: `ListWorkflowsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]`
- **Error**: `ListWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsWorkflowsRequest` | `amazon_connect/models/domains_workflows_request.py` |
| `DomainsWorkflowsRequestDict` | `amazon_connect/models/domains_workflows_request.py` |
| `ListWorkflowsResponse` | `amazon_connect/models/list_workflows_response.py` |
| `ListWorkflowsErrorBody` | `amazon_connect/errors/list_workflows_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

