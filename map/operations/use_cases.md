<!-- Generated file — do not edit; regenerated with the SDK. -->

# UseCases — operations

Accessor: `client.use_cases` · Source: `amazon_connect/apis/use_cases.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.use_cases.create_use_case

- **Route**: `PUT /instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_use_case(instance_id: str, integration_association_id: str, *, body: InstanceIntegrationAssociationsUseCasesRequest | InstanceIntegrationAssociationsUseCasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `integration_association_id`
- **Params**: `instance_id` — path `InstanceId` · `integration_association_id` — path `IntegrationAssociationId` · `body` — JSON body
- **Returns (parsed)**: `CreateUseCaseResponse`
- **Returns (raw)**: `ApiResult[CreateUseCaseResponse, CreateUseCaseErrorBody]`
- **Error**: `CreateUseCaseErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceIntegrationAssociationsUseCasesRequest` | `amazon_connect/models/instance_integration_associations_use_cases_request.py` |
| `InstanceIntegrationAssociationsUseCasesRequestDict` | `amazon_connect/models/instance_integration_associations_use_cases_request.py` |
| `CreateUseCaseResponse` | `amazon_connect/models/create_use_case_response.py` |
| `CreateUseCaseErrorBody` | `amazon_connect/errors/create_use_case_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.use_cases.delete_use_case

- **Route**: `DELETE /instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases/{UseCaseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_use_case(instance_id: str, integration_association_id: str, use_case_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `integration_association_id`, `use_case_id`
- **Params**: `instance_id` — path `InstanceId` · `integration_association_id` — path `IntegrationAssociationId` · `use_case_id` — path `UseCaseId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteUseCaseErrorBody]`
- **Error**: `DeleteUseCaseErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUseCaseErrorBody` | `amazon_connect/errors/delete_use_case_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.use_cases.list_use_cases

- **Route**: `GET /instance/{InstanceId}/integration-associations/{IntegrationAssociationId}/use-cases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_use_cases(instance_id: str, integration_association_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `integration_association_id`
- **Params**: `instance_id` — path `InstanceId` · `integration_association_id` — path `IntegrationAssociationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListUseCasesResponse`
- **Returns (raw)**: `ApiResult[ListUseCasesResponse, ListUseCasesErrorBody]`
- **Error**: `ListUseCasesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUseCasesResponse` | `amazon_connect/models/list_use_cases_response.py` |
| `ListUseCasesErrorBody` | `amazon_connect/errors/list_use_cases_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

