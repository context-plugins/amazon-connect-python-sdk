<!-- Generated file — do not edit; regenerated with the SDK. -->

# RelatedItems — operations

Accessor: `client.related_items` · Source: `amazon_connect/apis/related_items.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.related_items.create_related_item

- **Route**: `POST /domains/{domainId}/cases/{caseId}/related-items/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_related_item(domain_id: str, case_id: str, *, body: DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId` · `body` — JSON body
- **Returns (parsed)**: `CreateRelatedItemResponse`
- **Returns (raw)**: `ApiResult[CreateRelatedItemResponse, CreateRelatedItemErrorBody]`
- **Error**: `CreateRelatedItemErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesRelatedItemsRequest` | `amazon_connect/models/domains_cases_related_items_request.py` |
| `DomainsCasesRelatedItemsRequestDict` | `amazon_connect/models/domains_cases_related_items_request.py` |
| `CreateRelatedItemResponse` | `amazon_connect/models/create_related_item_response.py` |
| `CreateRelatedItemErrorBody` | `amazon_connect/errors/create_related_item_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.related_items.delete_related_item

- **Route**: `DELETE /domains/{domainId}/cases/{caseId}/related-items/{relatedItemId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_related_item(domain_id: str, case_id: str, related_item_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`, `related_item_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId` · `related_item_id` — path `relatedItemId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRelatedItemErrorBody]`
- **Error**: `DeleteRelatedItemErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRelatedItemErrorBody` | `amazon_connect/errors/delete_related_item_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.related_items.update_related_item

- **Route**: `PUT /domains/{domainId}/cases/{caseId}/related-items/{relatedItemId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def update_related_item(domain_id: str, case_id: str, related_item_id: str, *, body: DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`, `related_item_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId` · `related_item_id` — path `relatedItemId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRelatedItemResponse`
- **Returns (raw)**: `ApiResult[UpdateRelatedItemResponse, UpdateRelatedItemErrorBody]`
- **Error**: `UpdateRelatedItemErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesRelatedItemsRelatedItemIdRequest` | `amazon_connect/models/domains_cases_related_items_related_item_id_request.py` |
| `DomainsCasesRelatedItemsRelatedItemIdRequestDict` | `amazon_connect/models/domains_cases_related_items_related_item_id_request.py` |
| `UpdateRelatedItemResponse` | `amazon_connect/models/update_related_item_response.py` |
| `UpdateRelatedItemErrorBody` | `amazon_connect/errors/update_related_item_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

