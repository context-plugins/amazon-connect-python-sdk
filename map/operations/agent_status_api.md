<!-- Generated file — do not edit; regenerated with the SDK. -->

# AgentStatusApi — operations

Accessor: `client.agent_status_api` · Source: `amazon_connect/apis/agent_status_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agent_status_api.create_agent_status

- **Route**: `PUT /agent-status/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_agent_status(instance_id: str, *, body: AgentStatusRequest | AgentStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateAgentStatusResponse`
- **Returns (raw)**: `ApiResult[CreateAgentStatusResponse, CreateAgentStatusErrorBody]`
- **Error**: `CreateAgentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentStatusRequest` | `amazon_connect/models/agent_status_request.py` |
| `AgentStatusRequestDict` | `amazon_connect/models/agent_status_request.py` |
| `CreateAgentStatusResponse` | `amazon_connect/models/create_agent_status_response.py` |
| `CreateAgentStatusErrorBody` | `amazon_connect/errors/create_agent_status_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.agent_status_api.describe_agent_status

- **Route**: `GET /agent-status/{InstanceId}/{AgentStatusId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_agent_status(instance_id: str, agent_status_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `agent_status_id`
- **Params**: `instance_id` — path `InstanceId` · `agent_status_id` — path `AgentStatusId`
- **Returns (parsed)**: `DescribeAgentStatusResponse`
- **Returns (raw)**: `ApiResult[DescribeAgentStatusResponse, DescribeAgentStatusErrorBody]`
- **Error**: `DescribeAgentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAgentStatusResponse` | `amazon_connect/models/describe_agent_status_response.py` |
| `DescribeAgentStatusErrorBody` | `amazon_connect/errors/describe_agent_status_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.agent_status_api.list_agent_statuses

- **Route**: `GET /agent-status/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_agent_statuses(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, agent_status_types: list[AgentStatusTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `agent_status_types` — query `AgentStatusTypes`
- **Returns (parsed)**: `ListAgentStatusResponse`
- **Returns (raw)**: `ApiResult[ListAgentStatusResponse, ListAgentStatusesErrorBody]`
- **Error**: `ListAgentStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentStatusTypeOrStr` | `amazon_connect/models/enums/agent_status_type.py` |
| `ListAgentStatusResponse` | `amazon_connect/models/list_agent_status_response.py` |
| `ListAgentStatusesErrorBody` | `amazon_connect/errors/list_agent_statuses_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.agent_status_api.update_agent_status

- **Route**: `POST /agent-status/{InstanceId}/{AgentStatusId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_agent_status(instance_id: str, agent_status_id: str, *, body: AgentStatusRequestUpdateAgentStatus | AgentStatusRequestUpdateAgentStatusDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `agent_status_id`
- **Params**: `instance_id` — path `InstanceId` · `agent_status_id` — path `AgentStatusId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateAgentStatusErrorBody]`
- **Error**: `UpdateAgentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentStatusRequestUpdateAgentStatus` | `amazon_connect/models/agent_status_request_update_agent_status.py` |
| `AgentStatusRequestUpdateAgentStatusDict` | `amazon_connect/models/agent_status_request_update_agent_status.py` |
| `UpdateAgentStatusErrorBody` | `amazon_connect/errors/update_agent_status_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

