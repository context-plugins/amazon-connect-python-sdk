<!-- Generated file — do not edit; regenerated with the SDK. -->

# AgentStatuses — operations

Accessor: `client.agent_statuses` · Source: `amazon_connect/apis/agent_statuses.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.agent_statuses.list_agent_statuses2

- **Route**: `GET /agent-status/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_agent_statuses2(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, agent_status_types: list[AgentStatusTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `agent_status_types` — query `AgentStatusTypes`
- **Returns (parsed)**: `ListAgentStatusResponse`
- **Returns (raw)**: `ApiResult[ListAgentStatusResponse, ListAgentStatuses2ErrorBody]`
- **Error**: `ListAgentStatuses2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentStatusTypeOrStr` | `amazon_connect/models/enums/agent_status_type.py` |
| `ListAgentStatusResponse` | `amazon_connect/models/list_agent_status_response.py` |
| `ListAgentStatuses2ErrorBody` | `amazon_connect/errors/list_agent_statuses2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

