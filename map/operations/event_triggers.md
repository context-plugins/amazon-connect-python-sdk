<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventTriggers — operations

Accessor: `client.event_triggers` · Source: `amazon_connect/apis/event_triggers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_triggers.create_event_trigger

- **Route**: `POST /domains/{DomainName}/event-triggers/{EventTriggerName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_event_trigger(domain_name: str, event_trigger_name: str, *, body: DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_trigger_name`
- **Params**: `domain_name` — path `DomainName` · `event_trigger_name` — path `EventTriggerName` · `body` — JSON body
- **Returns (parsed)**: `CreateEventTriggerResponse`
- **Returns (raw)**: `ApiResult[CreateEventTriggerResponse, CreateEventTriggerErrorBody]`
- **Error**: `CreateEventTriggerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsEventTriggersRequest` | `amazon_connect/models/domains_event_triggers_request.py` |
| `DomainsEventTriggersRequestDict` | `amazon_connect/models/domains_event_triggers_request.py` |
| `CreateEventTriggerResponse` | `amazon_connect/models/create_event_trigger_response.py` |
| `CreateEventTriggerErrorBody` | `amazon_connect/errors/create_event_trigger_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_triggers.delete_event_trigger

- **Route**: `DELETE /domains/{DomainName}/event-triggers/{EventTriggerName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_event_trigger(domain_name: str, event_trigger_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_trigger_name`
- **Params**: `domain_name` — path `DomainName` · `event_trigger_name` — path `EventTriggerName`
- **Returns (parsed)**: `DeleteEventTriggerResponse`
- **Returns (raw)**: `ApiResult[DeleteEventTriggerResponse, DeleteEventTriggerErrorBody]`
- **Error**: `DeleteEventTriggerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEventTriggerResponse` | `amazon_connect/models/delete_event_trigger_response.py` |
| `DeleteEventTriggerErrorBody` | `amazon_connect/errors/delete_event_trigger_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_triggers.get_event_trigger

- **Route**: `GET /domains/{DomainName}/event-triggers/{EventTriggerName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_event_trigger(domain_name: str, event_trigger_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_trigger_name`
- **Params**: `domain_name` — path `DomainName` · `event_trigger_name` — path `EventTriggerName`
- **Returns (parsed)**: `GetEventTriggerResponse`
- **Returns (raw)**: `ApiResult[GetEventTriggerResponse, GetEventTriggerErrorBody]`
- **Error**: `GetEventTriggerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventTriggerResponse` | `amazon_connect/models/get_event_trigger_response.py` |
| `GetEventTriggerErrorBody` | `amazon_connect/errors/get_event_trigger_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_triggers.list_event_triggers

- **Route**: `GET /domains/{DomainName}/event-triggers`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_event_triggers(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListEventTriggersResponse`
- **Returns (raw)**: `ApiResult[ListEventTriggersResponse, ListEventTriggersErrorBody]`
- **Error**: `ListEventTriggersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEventTriggersResponse` | `amazon_connect/models/list_event_triggers_response.py` |
| `ListEventTriggersErrorBody` | `amazon_connect/errors/list_event_triggers_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_triggers.update_event_trigger

- **Route**: `PUT /domains/{DomainName}/event-triggers/{EventTriggerName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_event_trigger(domain_name: str, event_trigger_name: str, *, body: DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_trigger_name`
- **Params**: `domain_name` — path `DomainName` · `event_trigger_name` — path `EventTriggerName` · `body` — JSON body
- **Returns (parsed)**: `UpdateEventTriggerResponse`
- **Returns (raw)**: `ApiResult[UpdateEventTriggerResponse, UpdateEventTriggerErrorBody]`
- **Error**: `UpdateEventTriggerErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsEventTriggersRequestUpdateEventTrigger` | `amazon_connect/models/domains_event_triggers_request_update_event_trigger.py` |
| `DomainsEventTriggersRequestUpdateEventTriggerDict` | `amazon_connect/models/domains_event_triggers_request_update_event_trigger.py` |
| `UpdateEventTriggerResponse` | `amazon_connect/models/update_event_trigger_response.py` |
| `UpdateEventTriggerErrorBody` | `amazon_connect/errors/update_event_trigger_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

