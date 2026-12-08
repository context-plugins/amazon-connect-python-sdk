<!-- Generated file — do not edit; regenerated with the SDK. -->

# SegmentDefinitions — operations

Accessor: `client.segment_definitions` · Source: `amazon_connect/apis/segment_definitions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.segment_definitions.create_segment_definition

- **Route**: `POST /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_segment_definition(domain_name: str, segment_definition_name: str, *, body: DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName` · `body` — JSON body
- **Returns (parsed)**: `CreateSegmentDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateSegmentDefinitionResponse, CreateSegmentDefinitionErrorBody]`
- **Error**: `CreateSegmentDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsSegmentDefinitionsRequest` | `amazon_connect/models/domains_segment_definitions_request.py` |
| `DomainsSegmentDefinitionsRequestDict` | `amazon_connect/models/domains_segment_definitions_request.py` |
| `CreateSegmentDefinitionResponse` | `amazon_connect/models/create_segment_definition_response.py` |
| `CreateSegmentDefinitionErrorBody` | `amazon_connect/errors/create_segment_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.segment_definitions.delete_segment_definition

- **Route**: `DELETE /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_segment_definition(domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName`
- **Returns (parsed)**: `DeleteSegmentDefinitionResponse`
- **Returns (raw)**: `ApiResult[DeleteSegmentDefinitionResponse, DeleteSegmentDefinitionErrorBody]`
- **Error**: `DeleteSegmentDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSegmentDefinitionResponse` | `amazon_connect/models/delete_segment_definition_response.py` |
| `DeleteSegmentDefinitionErrorBody` | `amazon_connect/errors/delete_segment_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.segment_definitions.get_segment_definition

- **Route**: `GET /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_segment_definition(domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName`
- **Returns (parsed)**: `GetSegmentDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetSegmentDefinitionResponse, GetSegmentDefinitionErrorBody]`
- **Error**: `GetSegmentDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSegmentDefinitionResponse` | `amazon_connect/models/get_segment_definition_response.py` |
| `GetSegmentDefinitionErrorBody` | `amazon_connect/errors/get_segment_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.segment_definitions.list_segment_definitions

- **Route**: `GET /domains/{DomainName}/segment-definitions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_segment_definitions(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListSegmentDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListSegmentDefinitionsResponse, ListSegmentDefinitionsErrorBody]`
- **Error**: `ListSegmentDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSegmentDefinitionsResponse` | `amazon_connect/models/list_segment_definitions_response.py` |
| `ListSegmentDefinitionsErrorBody` | `amazon_connect/errors/list_segment_definitions_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

