<!-- Generated file — do not edit; regenerated with the SDK. -->

# CaseRules — operations

Accessor: `client.case_rules` · Source: `amazon_connect/apis/case_rules.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.case_rules.create_case_rule

- **Route**: `POST /domains/{domainId}/case-rules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_case_rule(domain_id: str, *, body: DomainsCaseRulesRequest | DomainsCaseRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `CreateCaseRuleResponse`
- **Returns (raw)**: `ApiResult[CreateCaseRuleResponse, CreateCaseRuleErrorBody]`
- **Error**: `CreateCaseRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCaseRulesRequest` | `amazon_connect/models/domains_case_rules_request.py` |
| `DomainsCaseRulesRequestDict` | `amazon_connect/models/domains_case_rules_request.py` |
| `CreateCaseRuleResponse` | `amazon_connect/models/create_case_rule_response.py` |
| `CreateCaseRuleErrorBody` | `amazon_connect/errors/create_case_rule_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.case_rules.delete_case_rule

- **Route**: `DELETE /domains/{domainId}/case-rules/{caseRuleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_case_rule(domain_id: str, case_rule_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_rule_id`
- **Params**: `domain_id` — path `domainId` · `case_rule_id` — path `caseRuleId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCaseRuleErrorBody]`
- **Error**: `DeleteCaseRuleErrorBody` — **Case A (typed)**
- **Error arms**: `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCaseRuleErrorBody` | `amazon_connect/errors/delete_case_rule_error.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.case_rules.update_case_rule

- **Route**: `PUT /domains/{domainId}/case-rules/{caseRuleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def update_case_rule(domain_id: str, case_rule_id: str, *, body: DomainsCaseRulesRequestUpdateCaseRule | DomainsCaseRulesRequestUpdateCaseRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_rule_id`
- **Params**: `domain_id` — path `domainId` · `case_rule_id` — path `caseRuleId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCaseRuleErrorBody]`
- **Error**: `UpdateCaseRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCaseRulesRequestUpdateCaseRule` | `amazon_connect/models/domains_case_rules_request_update_case_rule.py` |
| `DomainsCaseRulesRequestUpdateCaseRuleDict` | `amazon_connect/models/domains_case_rules_request_update_case_rule.py` |
| `UpdateCaseRuleErrorBody` | `amazon_connect/errors/update_case_rule_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

