<!-- Generated file — do not edit; regenerated with the SDK. -->

# Domains — operations

Accessor: `client.domains` · Source: `amazon_connect/apis/domains.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domains.list_domains2

- **Route**: `GET /domains`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_domains2(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ProfileListDomainsResponse`
- **Returns (raw)**: `ApiResult[ProfileListDomainsResponse, ListDomains2ErrorBody]`
- **Error**: `ListDomains2ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileListDomainsResponse` | `amazon_connect/models/profile_list_domains_response.py` |
| `ListDomains2ErrorBody` | `amazon_connect/errors/list_domains2_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domains.list_domains_amazon_connect_service_domains_api

- **Route**: `POST /#ListDomains`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_domains_amazon_connect_service_domains_api(x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDomainsAmazonConnectServiceDomainsApiErrorBody]`
- **Error**: `ListDomainsAmazonConnectServiceDomainsApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDomainsOrStr` | `amazon_connect/models/enums/x_amz_target_list_domains.py` |
| `ListDomainsAmazonConnectServiceDomainsApiErrorBody` | `amazon_connect/errors/list_domains_amazon_connect_service_domains_api_error.py` |

