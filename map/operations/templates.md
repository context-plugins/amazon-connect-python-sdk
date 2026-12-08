<!-- Generated file — do not edit; regenerated with the SDK. -->

# Templates — operations

Accessor: `client.templates` · Source: `amazon_connect/apis/templates.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.templates.create_template

- **Route**: `POST /domains/{domainId}/templates`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def create_template(domain_id: str, *, body: DomainsTemplatesRequest | DomainsTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `CreateTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateTemplateResponse, CreateTemplateErrorBody]`
- **Error**: `CreateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsTemplatesRequest` | `amazon_connect/models/domains_templates_request.py` |
| `DomainsTemplatesRequestDict` | `amazon_connect/models/domains_templates_request.py` |
| `CreateTemplateResponse` | `amazon_connect/models/create_template_response.py` |
| `CreateTemplateErrorBody` | `amazon_connect/errors/create_template_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.templates.delete_template

- **Route**: `DELETE /domains/{domainId}/templates/{templateId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def delete_template(domain_id: str, template_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `template_id`
- **Params**: `domain_id` — path `domainId` · `template_id` — path `templateId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTemplateErrorBody]`
- **Error**: `DeleteTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTemplateErrorBody` | `amazon_connect/errors/delete_template_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.templates.get_profile_object_type_template

- **Route**: `GET /templates/{TemplateId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_profile_object_type_template(template_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_id`
- **Params**: `template_id` — path `TemplateId`
- **Returns (parsed)**: `GetProfileObjectTypeTemplateResponse`
- **Returns (raw)**: `ApiResult[GetProfileObjectTypeTemplateResponse, GetProfileObjectTypeTemplateErrorBody]`
- **Error**: `GetProfileObjectTypeTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProfileObjectTypeTemplateResponse` | `amazon_connect/models/get_profile_object_type_template_response.py` |
| `GetProfileObjectTypeTemplateErrorBody` | `amazon_connect/errors/get_profile_object_type_template_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.templates.get_template

- **Route**: `POST /domains/{domainId}/templates/{templateId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_template(domain_id: str, template_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `template_id`
- **Params**: `domain_id` — path `domainId` · `template_id` — path `templateId`
- **Returns (parsed)**: `GetTemplateResponse`
- **Returns (raw)**: `ApiResult[GetTemplateResponse, GetTemplateErrorBody]`
- **Error**: `GetTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTemplateResponse` | `amazon_connect/models/get_template_response.py` |
| `GetTemplateErrorBody` | `amazon_connect/errors/get_template_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.templates.list_profile_object_type_templates

- **Route**: `GET /templates`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_profile_object_type_templates(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListProfileObjectTypeTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListProfileObjectTypeTemplatesResponse, ListProfileObjectTypeTemplatesErrorBody]`
- **Error**: `ListProfileObjectTypeTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProfileObjectTypeTemplatesResponse` | `amazon_connect/models/list_profile_object_type_templates_response.py` |
| `ListProfileObjectTypeTemplatesErrorBody` | `amazon_connect/errors/list_profile_object_type_templates_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.templates.update_template

- **Route**: `PUT /domains/{domainId}/templates/{templateId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def update_template(domain_id: str, template_id: str, *, body: DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `template_id`
- **Params**: `domain_id` — path `domainId` · `template_id` — path `templateId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateTemplateErrorBody]`
- **Error**: `UpdateTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsTemplatesRequestUpdateTemplate` | `amazon_connect/models/domains_templates_request_update_template.py` |
| `DomainsTemplatesRequestUpdateTemplateDict` | `amazon_connect/models/domains_templates_request_update_template.py` |
| `UpdateTemplateErrorBody` | `amazon_connect/errors/update_template_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

