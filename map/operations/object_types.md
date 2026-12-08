<!-- Generated file — do not edit; regenerated with the SDK. -->

# ObjectTypes — operations

Accessor: `client.object_types` · Source: `amazon_connect/apis/object_types.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.object_types.delete_profile_object_type

- **Route**: `DELETE /domains/{DomainName}/object-types/{ObjectTypeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_profile_object_type(domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName`
- **Returns (parsed)**: `DeleteProfileObjectTypeResponse`
- **Returns (raw)**: `ApiResult[DeleteProfileObjectTypeResponse, DeleteProfileObjectTypeErrorBody]`
- **Error**: `DeleteProfileObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProfileObjectTypeResponse` | `amazon_connect/models/delete_profile_object_type_response.py` |
| `DeleteProfileObjectTypeErrorBody` | `amazon_connect/errors/delete_profile_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.object_types.get_profile_object_type

- **Route**: `GET /domains/{DomainName}/object-types/{ObjectTypeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_profile_object_type(domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName`
- **Returns (parsed)**: `GetProfileObjectTypeResponse`
- **Returns (raw)**: `ApiResult[GetProfileObjectTypeResponse, GetProfileObjectTypeErrorBody]`
- **Error**: `GetProfileObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProfileObjectTypeResponse` | `amazon_connect/models/get_profile_object_type_response.py` |
| `GetProfileObjectTypeErrorBody` | `amazon_connect/errors/get_profile_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.object_types.list_profile_object_types

- **Route**: `GET /domains/{DomainName}/object-types`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_profile_object_types(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListProfileObjectTypesResponse`
- **Returns (raw)**: `ApiResult[ListProfileObjectTypesResponse, ListProfileObjectTypesErrorBody]`
- **Error**: `ListProfileObjectTypesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProfileObjectTypesResponse` | `amazon_connect/models/list_profile_object_types_response.py` |
| `ListProfileObjectTypesErrorBody` | `amazon_connect/errors/list_profile_object_types_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.object_types.put_profile_object_type

- **Route**: `PUT /domains/{DomainName}/object-types/{ObjectTypeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_profile_object_type(domain_name: str, object_type_name: str, *, body: DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName` · `body` — JSON body
- **Returns (parsed)**: `PutProfileObjectTypeResponse`
- **Returns (raw)**: `ApiResult[PutProfileObjectTypeResponse, PutProfileObjectTypeErrorBody]`
- **Error**: `PutProfileObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsObjectTypesRequest` | `amazon_connect/models/domains_object_types_request.py` |
| `DomainsObjectTypesRequestDict` | `amazon_connect/models/domains_object_types_request.py` |
| `PutProfileObjectTypeResponse` | `amazon_connect/models/put_profile_object_type_response.py` |
| `PutProfileObjectTypeErrorBody` | `amazon_connect/errors/put_profile_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

