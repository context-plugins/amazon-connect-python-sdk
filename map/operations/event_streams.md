<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventStreams — operations

Accessor: `client.event_streams` · Source: `amazon_connect/apis/event_streams.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_streams.create_event_stream

- **Route**: `POST /domains/{DomainName}/event-streams/{EventStreamName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_event_stream(domain_name: str, event_stream_name: str, *, body: DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_stream_name`
- **Params**: `domain_name` — path `DomainName` · `event_stream_name` — path `EventStreamName` · `body` — JSON body
- **Returns (parsed)**: `CreateEventStreamResponse`
- **Returns (raw)**: `ApiResult[CreateEventStreamResponse, CreateEventStreamErrorBody]`
- **Error**: `CreateEventStreamErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsEventStreamsRequest` | `amazon_connect/models/domains_event_streams_request.py` |
| `DomainsEventStreamsRequestDict` | `amazon_connect/models/domains_event_streams_request.py` |
| `CreateEventStreamResponse` | `amazon_connect/models/create_event_stream_response.py` |
| `CreateEventStreamErrorBody` | `amazon_connect/errors/create_event_stream_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_streams.delete_event_stream

- **Route**: `DELETE /domains/{DomainName}/event-streams/{EventStreamName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_event_stream(domain_name: str, event_stream_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_stream_name`
- **Params**: `domain_name` — path `DomainName` · `event_stream_name` — path `EventStreamName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEventStreamErrorBody]`
- **Error**: `DeleteEventStreamErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEventStreamErrorBody` | `amazon_connect/errors/delete_event_stream_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_streams.get_event_stream

- **Route**: `GET /domains/{DomainName}/event-streams/{EventStreamName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_event_stream(domain_name: str, event_stream_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `event_stream_name`
- **Params**: `domain_name` — path `DomainName` · `event_stream_name` — path `EventStreamName`
- **Returns (parsed)**: `GetEventStreamResponse`
- **Returns (raw)**: `ApiResult[GetEventStreamResponse, GetEventStreamErrorBody]`
- **Error**: `GetEventStreamErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventStreamResponse` | `amazon_connect/models/get_event_stream_response.py` |
| `GetEventStreamErrorBody` | `amazon_connect/errors/get_event_stream_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.event_streams.list_event_streams

- **Route**: `GET /domains/{DomainName}/event-streams`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_event_streams(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListEventStreamsResponse`
- **Returns (raw)**: `ApiResult[ListEventStreamsResponse, ListEventStreamsErrorBody]`
- **Error**: `ListEventStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEventStreamsResponse` | `amazon_connect/models/list_event_streams_response.py` |
| `ListEventStreamsErrorBody` | `amazon_connect/errors/list_event_streams_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

