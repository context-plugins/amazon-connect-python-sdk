<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainObjectTypes — operations

Accessor: `client.domain_object_types` · Source: `amazon_connect/apis/domain_object_types.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain_object_types.delete_domain_object_type

- **Route**: `DELETE /domains/{DomainName}/domain-object-types/{ObjectTypeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_domain_object_type(domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDomainObjectTypeErrorBody]`
- **Error**: `DeleteDomainObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainObjectTypeErrorBody` | `amazon_connect/errors/delete_domain_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_object_types.get_domain_object_type

- **Route**: `GET /domains/{DomainName}/domain-object-types/{ObjectTypeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_domain_object_type(domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName`
- **Returns (parsed)**: `GetDomainObjectTypeResponse`
- **Returns (raw)**: `ApiResult[GetDomainObjectTypeResponse, GetDomainObjectTypeErrorBody]`
- **Error**: `GetDomainObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainObjectTypeResponse` | `amazon_connect/models/get_domain_object_type_response.py` |
| `GetDomainObjectTypeErrorBody` | `amazon_connect/errors/get_domain_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_object_types.list_domain_object_types

- **Route**: `GET /domains/{DomainName}/domain-object-types`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_domain_object_types(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListDomainObjectTypesResponse`
- **Returns (raw)**: `ApiResult[ListDomainObjectTypesResponse, ListDomainObjectTypesErrorBody]`
- **Error**: `ListDomainObjectTypesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainObjectTypesResponse` | `amazon_connect/models/list_domain_object_types_response.py` |
| `ListDomainObjectTypesErrorBody` | `amazon_connect/errors/list_domain_object_types_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_object_types.put_domain_object_type

- **Route**: `PUT /domains/{DomainName}/domain-object-types/{ObjectTypeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_domain_object_type(domain_name: str, object_type_name: str, *, body: DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName` · `body` — JSON body
- **Returns (parsed)**: `PutDomainObjectTypeResponse`
- **Returns (raw)**: `ApiResult[PutDomainObjectTypeResponse, PutDomainObjectTypeErrorBody]`
- **Error**: `PutDomainObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsDomainObjectTypesRequest` | `amazon_connect/models/domains_domain_object_types_request.py` |
| `DomainsDomainObjectTypesRequestDict` | `amazon_connect/models/domains_domain_object_types_request.py` |
| `PutDomainObjectTypeResponse` | `amazon_connect/models/put_domain_object_type_response.py` |
| `PutDomainObjectTypeErrorBody` | `amazon_connect/errors/put_domain_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

