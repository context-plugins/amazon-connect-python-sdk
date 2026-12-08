<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExtractionDefinitions — operations

Accessor: `client.extraction_definitions` · Source: `amazon_connect/apis/extraction_definitions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.extraction_definitions.create_extraction_definition

- **Route**: `POST /extraction-definitions/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_extraction_definition(instance_id: str, *, body: ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateExtractionDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateExtractionDefinitionResponse, CreateExtractionDefinitionErrorBody]`
- **Error**: `CreateExtractionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExtractionDefinitionsRequest` | `amazon_connect/models/extraction_definitions_request.py` |
| `ExtractionDefinitionsRequestDict` | `amazon_connect/models/extraction_definitions_request.py` |
| `CreateExtractionDefinitionResponse` | `amazon_connect/models/create_extraction_definition_response.py` |
| `CreateExtractionDefinitionErrorBody` | `amazon_connect/errors/create_extraction_definition_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.extraction_definitions.delete_extraction_definition

- **Route**: `DELETE /extraction-definitions/{InstanceId}/{ExtractionDefinitionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_extraction_definition(instance_id: str, extraction_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `extraction_definition_id`
- **Params**: `instance_id` — path `InstanceId` · `extraction_definition_id` — path `ExtractionDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteExtractionDefinitionErrorBody]`
- **Error**: `DeleteExtractionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteExtractionDefinitionErrorBody` | `amazon_connect/errors/delete_extraction_definition_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.extraction_definitions.describe_extraction_definition

- **Route**: `GET /extraction-definitions/{InstanceId}/{ExtractionDefinitionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_extraction_definition(instance_id: str, extraction_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `extraction_definition_id`
- **Params**: `instance_id` — path `InstanceId` · `extraction_definition_id` — path `ExtractionDefinitionId`
- **Returns (parsed)**: `DescribeExtractionDefinitionResponse`
- **Returns (raw)**: `ApiResult[DescribeExtractionDefinitionResponse, DescribeExtractionDefinitionErrorBody]`
- **Error**: `DescribeExtractionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeExtractionDefinitionResponse` | `amazon_connect/models/describe_extraction_definition_response.py` |
| `DescribeExtractionDefinitionErrorBody` | `amazon_connect/errors/describe_extraction_definition_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.extraction_definitions.list_extraction_definitions

- **Route**: `GET /extraction-definitions/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_extraction_definitions(instance_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListExtractionDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListExtractionDefinitionsResponse, ListExtractionDefinitionsErrorBody]`
- **Error**: `ListExtractionDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExtractionDefinitionsResponse` | `amazon_connect/models/list_extraction_definitions_response.py` |
| `ListExtractionDefinitionsErrorBody` | `amazon_connect/errors/list_extraction_definitions_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.extraction_definitions.update_extraction_definition

- **Route**: `PUT /extraction-definitions/{InstanceId}/{ExtractionDefinitionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_extraction_definition(extraction_definition_id: str, instance_id: str, *, body: ExtractionDefinitionsRequestUpdateExtractionDefinition | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `extraction_definition_id`, `instance_id`
- **Params**: `extraction_definition_id` — path `ExtractionDefinitionId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateExtractionDefinitionErrorBody]`
- **Error**: `UpdateExtractionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExtractionDefinitionsRequestUpdateExtractionDefinition` | `amazon_connect/models/extraction_definitions_request_update_extraction_definition.py` |
| `ExtractionDefinitionsRequestUpdateExtractionDefinitionDict` | `amazon_connect/models/extraction_definitions_request_update_extraction_definition.py` |
| `UpdateExtractionDefinitionErrorBody` | `amazon_connect/errors/update_extraction_definition_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

