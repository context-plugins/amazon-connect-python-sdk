<!-- Generated file — do not edit; regenerated with the SDK. -->

# Layouts — operations

Accessor: `client.layouts` · Source: `amazon_connect/apis/layouts.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.layouts.create_domain_layout

- **Route**: `POST /domains/{DomainName}/layouts/{LayoutDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_domain_layout(domain_name: str, layout_definition_name: str, *, body: DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `layout_definition_name`
- **Params**: `domain_name` — path `DomainName` · `layout_definition_name` — path `LayoutDefinitionName` · `body` — JSON body
- **Returns (parsed)**: `CreateDomainLayoutResponse`
- **Returns (raw)**: `ApiResult[CreateDomainLayoutResponse, CreateDomainLayoutErrorBody]`
- **Error**: `CreateDomainLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsLayoutsRequestCreateDomainLayout` | `amazon_connect/models/domains_layouts_request_create_domain_layout.py` |
| `DomainsLayoutsRequestCreateDomainLayoutDict` | `amazon_connect/models/domains_layouts_request_create_domain_layout.py` |
| `CreateDomainLayoutResponse` | `amazon_connect/models/create_domain_layout_response.py` |
| `CreateDomainLayoutErrorBody` | `amazon_connect/errors/create_domain_layout_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.layouts.create_layout

- **Route**: `POST /domains/{domainId}/layouts`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_layout(domain_id: str, *, body: DomainsLayoutsRequest | DomainsLayoutsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `CreateLayoutResponse`
- **Returns (raw)**: `ApiResult[CreateLayoutResponse, CreateLayoutErrorBody]`
- **Error**: `CreateLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsLayoutsRequest` | `amazon_connect/models/domains_layouts_request.py` |
| `DomainsLayoutsRequestDict` | `amazon_connect/models/domains_layouts_request.py` |
| `CreateLayoutResponse` | `amazon_connect/models/create_layout_response.py` |
| `CreateLayoutErrorBody` | `amazon_connect/errors/create_layout_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.layouts.delete_domain_layout

- **Route**: `DELETE /domains/{DomainName}/layouts/{LayoutDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_domain_layout(domain_name: str, layout_definition_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `layout_definition_name`
- **Params**: `domain_name` — path `DomainName` · `layout_definition_name` — path `LayoutDefinitionName`
- **Returns (parsed)**: `DeleteDomainLayoutResponse`
- **Returns (raw)**: `ApiResult[DeleteDomainLayoutResponse, DeleteDomainLayoutErrorBody]`
- **Error**: `DeleteDomainLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDomainLayoutResponse` | `amazon_connect/models/delete_domain_layout_response.py` |
| `DeleteDomainLayoutErrorBody` | `amazon_connect/errors/delete_domain_layout_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.layouts.delete_layout

- **Route**: `DELETE /domains/{domainId}/layouts/{layoutId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_layout(domain_id: str, layout_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `layout_id`
- **Params**: `domain_id` — path `domainId` · `layout_id` — path `layoutId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLayoutErrorBody]`
- **Error**: `DeleteLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLayoutErrorBody` | `amazon_connect/errors/delete_layout_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.layouts.get_domain_layout

- **Route**: `GET /domains/{DomainName}/layouts/{LayoutDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_domain_layout(domain_name: str, layout_definition_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `layout_definition_name`
- **Params**: `domain_name` — path `DomainName` · `layout_definition_name` — path `LayoutDefinitionName`
- **Returns (parsed)**: `GetDomainLayoutResponse`
- **Returns (raw)**: `ApiResult[GetDomainLayoutResponse, GetDomainLayoutErrorBody]`
- **Error**: `GetDomainLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDomainLayoutResponse` | `amazon_connect/models/get_domain_layout_response.py` |
| `GetDomainLayoutErrorBody` | `amazon_connect/errors/get_domain_layout_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.layouts.get_layout

- **Route**: `POST /domains/{domainId}/layouts/{layoutId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_layout(domain_id: str, layout_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `layout_id`
- **Params**: `domain_id` — path `domainId` · `layout_id` — path `layoutId`
- **Returns (parsed)**: `GetLayoutResponse`
- **Returns (raw)**: `ApiResult[GetLayoutResponse, GetLayoutErrorBody]`
- **Error**: `GetLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLayoutResponse` | `amazon_connect/models/get_layout_response.py` |
| `GetLayoutErrorBody` | `amazon_connect/errors/get_layout_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.layouts.list_domain_layouts

- **Route**: `GET /domains/{DomainName}/layouts`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_domain_layouts(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListDomainLayoutsResponse`
- **Returns (raw)**: `ApiResult[ListDomainLayoutsResponse, ListDomainLayoutsErrorBody]`
- **Error**: `ListDomainLayoutsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDomainLayoutsResponse` | `amazon_connect/models/list_domain_layouts_response.py` |
| `ListDomainLayoutsErrorBody` | `amazon_connect/errors/list_domain_layouts_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.layouts.update_domain_layout

- **Route**: `PUT /domains/{DomainName}/layouts/{LayoutDefinitionName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_domain_layout(domain_name: str, layout_definition_name: str, *, body: DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `layout_definition_name`
- **Params**: `domain_name` — path `DomainName` · `layout_definition_name` — path `LayoutDefinitionName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDomainLayoutResponse`
- **Returns (raw)**: `ApiResult[UpdateDomainLayoutResponse, UpdateDomainLayoutErrorBody]`
- **Error**: `UpdateDomainLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsLayoutsRequestUpdateDomainLayout` | `amazon_connect/models/domains_layouts_request_update_domain_layout.py` |
| `DomainsLayoutsRequestUpdateDomainLayoutDict` | `amazon_connect/models/domains_layouts_request_update_domain_layout.py` |
| `UpdateDomainLayoutResponse` | `amazon_connect/models/update_domain_layout_response.py` |
| `UpdateDomainLayoutErrorBody` | `amazon_connect/errors/update_domain_layout_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.layouts.update_layout

- **Route**: `PUT /domains/{domainId}/layouts/{layoutId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def update_layout(domain_id: str, layout_id: str, *, body: DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `layout_id`
- **Params**: `domain_id` — path `domainId` · `layout_id` — path `layoutId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateLayoutErrorBody]`
- **Error**: `UpdateLayoutErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsLayoutsRequestUpdateLayout` | `amazon_connect/models/domains_layouts_request_update_layout.py` |
| `DomainsLayoutsRequestUpdateLayoutDict` | `amazon_connect/models/domains_layouts_request_update_layout.py` |
| `UpdateLayoutErrorBody` | `amazon_connect/errors/update_layout_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

