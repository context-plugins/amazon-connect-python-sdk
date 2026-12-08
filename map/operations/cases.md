<!-- Generated file — do not edit; regenerated with the SDK. -->

# Cases — operations

Accessor: `client.cases` · Source: `amazon_connect/apis/cases.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cases.create_case

- **Route**: `POST /domains/{domainId}/cases`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_case(domain_id: str, *, body: DomainsCasesRequest | DomainsCasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `CreateCaseResponse`
- **Returns (raw)**: `ApiResult[CreateCaseResponse, CreateCaseErrorBody]`
- **Error**: `CreateCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesRequest` | `amazon_connect/models/domains_cases_request.py` |
| `DomainsCasesRequestDict` | `amazon_connect/models/domains_cases_request.py` |
| `CreateCaseResponse` | `amazon_connect/models/create_case_response.py` |
| `CreateCaseErrorBody` | `amazon_connect/errors/create_case_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.cases.delete_case

- **Route**: `DELETE /domains/{domainId}/cases/{caseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_case(domain_id: str, case_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCaseErrorBody]`
- **Error**: `DeleteCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCaseErrorBody` | `amazon_connect/errors/delete_case_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.cases.get_case

- **Route**: `POST /domains/{domainId}/cases/{caseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_case(case_id: str, domain_id: str, *, body: DomainsCasesRequestGetCase | DomainsCasesRequestGetCaseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `case_id`, `domain_id`
- **Params**: `case_id` — path `caseId` · `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `GetCaseResponse`
- **Returns (raw)**: `ApiResult[GetCaseResponse, GetCaseErrorBody]`
- **Error**: `GetCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesRequestGetCase` | `amazon_connect/models/domains_cases_request_get_case.py` |
| `DomainsCasesRequestGetCaseDict` | `amazon_connect/models/domains_cases_request_get_case.py` |
| `GetCaseResponse` | `amazon_connect/models/get_case_response.py` |
| `GetCaseErrorBody` | `amazon_connect/errors/get_case_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.cases.update_case

- **Route**: `PUT /domains/{domainId}/cases/{caseId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def update_case(domain_id: str, case_id: str, *, body: DomainsCasesRequestUpdateCase | DomainsCasesRequestUpdateCaseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCaseErrorBody]`
- **Error**: `UpdateCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesRequestUpdateCase` | `amazon_connect/models/domains_cases_request_update_case.py` |
| `DomainsCasesRequestUpdateCaseDict` | `amazon_connect/models/domains_cases_request_update_case.py` |
| `UpdateCaseErrorBody` | `amazon_connect/errors/update_case_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

