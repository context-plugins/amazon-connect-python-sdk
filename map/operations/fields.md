<!-- Generated file — do not edit; regenerated with the SDK. -->

# Fields — operations

Accessor: `client.fields` · Source: `amazon_connect/apis/fields.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fields.create_field

- **Route**: `POST /domains/{domainId}/fields`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_field(domain_id: str, *, body: DomainsFieldsRequest | DomainsFieldsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `CreateFieldResponse`
- **Returns (raw)**: `ApiResult[CreateFieldResponse, CreateFieldErrorBody]`
- **Error**: `CreateFieldErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsFieldsRequest` | `amazon_connect/models/domains_fields_request.py` |
| `DomainsFieldsRequestDict` | `amazon_connect/models/domains_fields_request.py` |
| `CreateFieldResponse` | `amazon_connect/models/create_field_response.py` |
| `CreateFieldErrorBody` | `amazon_connect/errors/create_field_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.fields.delete_field

- **Route**: `DELETE /domains/{domainId}/fields/{fieldId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_field(domain_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `field_id`
- **Params**: `domain_id` — path `domainId` · `field_id` — path `fieldId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFieldErrorBody]`
- **Error**: `DeleteFieldErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFieldErrorBody` | `amazon_connect/errors/delete_field_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.fields.update_field

- **Route**: `PUT /domains/{domainId}/fields/{fieldId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def update_field(domain_id: str, field_id: str, *, body: DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `field_id`
- **Params**: `domain_id` — path `domainId` · `field_id` — path `fieldId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFieldErrorBody]`
- **Error**: `UpdateFieldErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsFieldsRequestUpdateField` | `amazon_connect/models/domains_fields_request_update_field.py` |
| `DomainsFieldsRequestUpdateFieldDict` | `amazon_connect/models/domains_fields_request_update_field.py` |
| `UpdateFieldErrorBody` | `amazon_connect/errors/update_field_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

