<!-- Generated file — do not edit; regenerated with the SDK. -->

# CalculatedAttributes — operations

Accessor: `client.calculated_attributes` · Source: `amazon_connect/apis/calculated_attributes.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calculated_attributes.create_calculated_attribute_definition

- **Route**: `POST /domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_calculated_attribute_definition(domain_name: str, calculated_attribute_name: str, *, body: DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `calculated_attribute_name`
- **Params**: `domain_name` — path `DomainName` · `calculated_attribute_name` — path `CalculatedAttributeName` · `body` — JSON body
- **Returns (parsed)**: `CreateCalculatedAttributeDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateCalculatedAttributeDefinitionResponse, CreateCalculatedAttributeDefinitionErrorBody]`
- **Error**: `CreateCalculatedAttributeDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCalculatedAttributesRequest` | `amazon_connect/models/domains_calculated_attributes_request.py` |
| `DomainsCalculatedAttributesRequestDict` | `amazon_connect/models/domains_calculated_attributes_request.py` |
| `CreateCalculatedAttributeDefinitionResponse` | `amazon_connect/models/create_calculated_attribute_definition_response.py` |
| `CreateCalculatedAttributeDefinitionErrorBody` | `amazon_connect/errors/create_calculated_attribute_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.calculated_attributes.delete_calculated_attribute_definition

- **Route**: `DELETE /domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_calculated_attribute_definition(domain_name: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `calculated_attribute_name`
- **Params**: `domain_name` — path `DomainName` · `calculated_attribute_name` — path `CalculatedAttributeName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCalculatedAttributeDefinitionErrorBody]`
- **Error**: `DeleteCalculatedAttributeDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCalculatedAttributeDefinitionErrorBody` | `amazon_connect/errors/delete_calculated_attribute_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.calculated_attributes.get_calculated_attribute_definition

- **Route**: `GET /domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_calculated_attribute_definition(domain_name: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `calculated_attribute_name`
- **Params**: `domain_name` — path `DomainName` · `calculated_attribute_name` — path `CalculatedAttributeName`
- **Returns (parsed)**: `GetCalculatedAttributeDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetCalculatedAttributeDefinitionResponse, GetCalculatedAttributeDefinitionErrorBody]`
- **Error**: `GetCalculatedAttributeDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCalculatedAttributeDefinitionResponse` | `amazon_connect/models/get_calculated_attribute_definition_response.py` |
| `GetCalculatedAttributeDefinitionErrorBody` | `amazon_connect/errors/get_calculated_attribute_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.calculated_attributes.get_calculated_attribute_for_profile

- **Route**: `GET /domains/{DomainName}/profile/{ProfileId}/calculated-attributes/{CalculatedAttributeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_calculated_attribute_for_profile(domain_name: str, profile_id: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `profile_id`, `calculated_attribute_name`
- **Params**: `domain_name` — path `DomainName` · `profile_id` — path `ProfileId` · `calculated_attribute_name` — path `CalculatedAttributeName`
- **Returns (parsed)**: `GetCalculatedAttributeForProfileResponse`
- **Returns (raw)**: `ApiResult[GetCalculatedAttributeForProfileResponse, GetCalculatedAttributeForProfileErrorBody]`
- **Error**: `GetCalculatedAttributeForProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCalculatedAttributeForProfileResponse` | `amazon_connect/models/get_calculated_attribute_for_profile_response.py` |
| `GetCalculatedAttributeForProfileErrorBody` | `amazon_connect/errors/get_calculated_attribute_for_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.calculated_attributes.list_calculated_attribute_definitions

- **Route**: `GET /domains/{DomainName}/calculated-attributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_calculated_attribute_definitions(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListCalculatedAttributeDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListCalculatedAttributeDefinitionsResponse, ListCalculatedAttributeDefinitionsErrorBody]`
- **Error**: `ListCalculatedAttributeDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCalculatedAttributeDefinitionsResponse` | `amazon_connect/models/list_calculated_attribute_definitions_response.py` |
| `ListCalculatedAttributeDefinitionsErrorBody` | `amazon_connect/errors/list_calculated_attribute_definitions_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.calculated_attributes.list_calculated_attributes_for_profile

- **Route**: `GET /domains/{DomainName}/profile/{ProfileId}/calculated-attributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_calculated_attributes_for_profile(domain_name: str, profile_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `profile_id`
- **Params**: `domain_name` — path `DomainName` · `profile_id` — path `ProfileId` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListCalculatedAttributesForProfileResponse`
- **Returns (raw)**: `ApiResult[ListCalculatedAttributesForProfileResponse, ListCalculatedAttributesForProfileErrorBody]`
- **Error**: `ListCalculatedAttributesForProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCalculatedAttributesForProfileResponse` | `amazon_connect/models/list_calculated_attributes_for_profile_response.py` |
| `ListCalculatedAttributesForProfileErrorBody` | `amazon_connect/errors/list_calculated_attributes_for_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.calculated_attributes.update_calculated_attribute_definition

- **Route**: `PUT /domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_calculated_attribute_definition(domain_name: str, calculated_attribute_name: str, *, body: DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `calculated_attribute_name`
- **Params**: `domain_name` — path `DomainName` · `calculated_attribute_name` — path `CalculatedAttributeName` · `body` — JSON body
- **Returns (parsed)**: `UpdateCalculatedAttributeDefinitionResponse`
- **Returns (raw)**: `ApiResult[UpdateCalculatedAttributeDefinitionResponse, UpdateCalculatedAttributeDefinitionErrorBody]`
- **Error**: `UpdateCalculatedAttributeDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition` | `amazon_connect/models/domains_calculated_attributes_request_update_calculated_attribute_definition.py` |
| `DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict` | `amazon_connect/models/domains_calculated_attributes_request_update_calculated_attribute_definition.py` |
| `UpdateCalculatedAttributeDefinitionResponse` | `amazon_connect/models/update_calculated_attribute_definition_response.py` |
| `UpdateCalculatedAttributeDefinitionErrorBody` | `amazon_connect/errors/update_calculated_attribute_definition_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

