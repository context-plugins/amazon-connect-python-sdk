<!-- Generated file — do not edit; regenerated with the SDK. -->

# DomainApi — operations

Accessor: `client.domain_api` · Source: `amazon_connect/apis/domain_api.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.domain_api.create_domain

- **Route**: `POST /domains`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_domain(*, body: DomainsRequest | DomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDomainResponse`
- **Returns (raw)**: `ApiResult[CreateDomainResponse, CreateDomainErrorBody]`
- **Error**: `CreateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRequest` | `amazon_connect/models/domains_request.py` |
| `DomainsRequestDict` | `amazon_connect/models/domains_request.py` |
| `CreateDomainResponse` | `amazon_connect/models/create_domain_response.py` |
| `CreateDomainErrorBody` | `amazon_connect/errors/create_domain_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.domain_api.create_domain_amazon_connect_service_domain_api

- **Route**: `POST /domains/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_domain_amazon_connect_service_domain_api(domain_name: str, *, body: DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `ProfileCreateDomainResponse`
- **Returns (raw)**: `ApiResult[ProfileCreateDomainResponse, CreateDomainAmazonConnectServiceDomainApiErrorBody]`
- **Error**: `CreateDomainAmazonConnectServiceDomainApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRequestCreateDomain` | `amazon_connect/models/domains_request_create_domain.py` |
| `DomainsRequestCreateDomainDict` | `amazon_connect/models/domains_request_create_domain.py` |
| `ProfileCreateDomainResponse` | `amazon_connect/models/profile_create_domain_response.py` |
| `CreateDomainAmazonConnectServiceDomainApiErrorBody` | `amazon_connect/errors/create_domain_amazon_connect_service_domain_api_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_api.create_domain_amazon_connect_service_domain_api_variant_athcqd

- **Route**: `POST /#CreateDomain`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_domain_amazon_connect_service_domain_api_variant_athcqd(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody]`
- **Error**: `CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_connect/models/enums/x_amz_target.py` |
| `CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody` | `amazon_connect/errors/create_domain_amazon_connect_service_domain_api_variant_athcqd_error.py` |

### client.domain_api.delete_domain

- **Route**: `DELETE /domains/{domainId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_domain(domain_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDomainErrorBody]`
- **Error**: `DeleteDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainErrorBody` | `amazon_connect/errors/delete_domain_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.domain_api.delete_domain_amazon_connect_service_domain_api

- **Route**: `DELETE /domains/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_domain_amazon_connect_service_domain_api(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `ProfileDeleteDomainResponse`
- **Returns (raw)**: `ApiResult[ProfileDeleteDomainResponse, DeleteDomainAmazonConnectServiceDomainApiErrorBody]`
- **Error**: `DeleteDomainAmazonConnectServiceDomainApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileDeleteDomainResponse` | `amazon_connect/models/profile_delete_domain_response.py` |
| `DeleteDomainAmazonConnectServiceDomainApiErrorBody` | `amazon_connect/errors/delete_domain_amazon_connect_service_domain_api_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_api.delete_domain_amazon_connect_service_domain_api_post

- **Route**: `POST /#DeleteDomain`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_domain_amazon_connect_service_domain_api_post(x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDomainAmazonConnectServiceDomainApiPostErrorBody]`
- **Error**: `DeleteDomainAmazonConnectServiceDomainApiPostErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDomainOrStr` | `amazon_connect/models/enums/x_amz_target_delete_domain.py` |
| `DeleteDomainAmazonConnectServiceDomainApiPostErrorBody` | `amazon_connect/errors/delete_domain_amazon_connect_service_domain_api_post_error.py` |

### client.domain_api.describe_domain

- **Route**: `POST /#DescribeDomain`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_domain(x_amz_target: XAmzTargetDescribeDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDomainErrorBody]`
- **Error**: `DescribeDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDomainOrStr` | `amazon_connect/models/enums/x_amz_target_describe_domain.py` |
| `DescribeDomainErrorBody` | `amazon_connect/errors/describe_domain_error.py` |

### client.domain_api.get_domain

- **Route**: `POST /domains/{domainId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_domain(domain_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId`
- **Returns (parsed)**: `GetDomainResponse`
- **Returns (raw)**: `ApiResult[GetDomainResponse, GetDomainErrorBody]`
- **Error**: `GetDomainErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainResponse` | `amazon_connect/models/get_domain_response.py` |
| `GetDomainErrorBody` | `amazon_connect/errors/get_domain_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.domain_api.get_domain_amazon_connect_service_domain_api

- **Route**: `GET /domains/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_domain_amazon_connect_service_domain_api(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `ProfileGetDomainResponse`
- **Returns (raw)**: `ApiResult[ProfileGetDomainResponse, GetDomainAmazonConnectServiceDomainApiErrorBody]`
- **Error**: `GetDomainAmazonConnectServiceDomainApiErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileGetDomainResponse` | `amazon_connect/models/profile_get_domain_response.py` |
| `GetDomainAmazonConnectServiceDomainApiErrorBody` | `amazon_connect/errors/get_domain_amazon_connect_service_domain_api_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_api.list_domains

- **Route**: `GET /domains`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_domains(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ProfileListDomainsResponse`
- **Returns (raw)**: `ApiResult[ProfileListDomainsResponse, ListDomainsErrorBody]`
- **Error**: `ListDomainsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileListDomainsResponse` | `amazon_connect/models/profile_list_domains_response.py` |
| `ListDomainsErrorBody` | `amazon_connect/errors/list_domains_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_api.list_domains_amazon_connect_service_domain_api

- **Route**: `POST /#ListDomains`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_domains_amazon_connect_service_domain_api(x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDomainsAmazonConnectServiceDomainApiErrorBody]`
- **Error**: `ListDomainsAmazonConnectServiceDomainApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDomainsOrStr` | `amazon_connect/models/enums/x_amz_target_list_domains.py` |
| `ListDomainsAmazonConnectServiceDomainApiErrorBody` | `amazon_connect/errors/list_domains_amazon_connect_service_domain_api_error.py` |

### client.domain_api.update_domain

- **Route**: `PUT /domains/{DomainName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_domain(domain_name: str, *, body: DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainResponse`
- **Returns (raw)**: `ApiResult[UpdateDomainResponse, UpdateDomainErrorBody]`
- **Error**: `UpdateDomainErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRequestUpdateDomain` | `amazon_connect/models/domains_request_update_domain.py` |
| `DomainsRequestUpdateDomainDict` | `amazon_connect/models/domains_request_update_domain.py` |
| `UpdateDomainResponse` | `amazon_connect/models/update_domain_response.py` |
| `UpdateDomainErrorBody` | `amazon_connect/errors/update_domain_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.domain_api.update_domain_amazon_connect_service_domain_api

- **Route**: `POST /#UpdateDomain`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def update_domain_amazon_connect_service_domain_api(x_amz_target: XAmzTargetUpdateDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDomainAmazonConnectServiceDomainApiErrorBody]`
- **Error**: `UpdateDomainAmazonConnectServiceDomainApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDomainOrStr` | `amazon_connect/models/enums/x_amz_target_update_domain.py` |
| `UpdateDomainAmazonConnectServiceDomainApiErrorBody` | `amazon_connect/errors/update_domain_amazon_connect_service_domain_api_error.py` |

