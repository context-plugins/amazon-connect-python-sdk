<!-- Generated file — do not edit; regenerated with the SDK. -->

# Overrides — operations

Accessor: `client.overrides` · Source: `amazon_connect/apis/overrides.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.overrides.create_hours_of_operation_override

- **Route**: `PUT /hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_hours_of_operation_override(instance_id: str, hours_of_operation_id: str, *, body: HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `body` — JSON body
- **Returns (parsed)**: `CreateHoursOfOperationOverrideResponse`
- **Returns (raw)**: `ApiResult[CreateHoursOfOperationOverrideResponse, CreateHoursOfOperationOverrideErrorBody]`
- **Error**: `CreateHoursOfOperationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HoursOfOperationsOverridesRequest` | `amazon_connect/models/hours_of_operations_overrides_request.py` |
| `HoursOfOperationsOverridesRequestDict` | `amazon_connect/models/hours_of_operations_overrides_request.py` |
| `CreateHoursOfOperationOverrideResponse` | `amazon_connect/models/create_hours_of_operation_override_response.py` |
| `CreateHoursOfOperationOverrideErrorBody` | `amazon_connect/errors/create_hours_of_operation_override_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.overrides.delete_hours_of_operation_override

- **Route**: `DELETE /hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_hours_of_operation_override(instance_id: str, hours_of_operation_id: str, hours_of_operation_override_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`, `hours_of_operation_override_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `hours_of_operation_override_id` — path `HoursOfOperationOverrideId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteHoursOfOperationOverrideErrorBody]`
- **Error**: `DeleteHoursOfOperationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteHoursOfOperationOverrideErrorBody` | `amazon_connect/errors/delete_hours_of_operation_override_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.overrides.describe_hours_of_operation_override

- **Route**: `GET /hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_hours_of_operation_override(instance_id: str, hours_of_operation_id: str, hours_of_operation_override_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`, `hours_of_operation_override_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `hours_of_operation_override_id` — path `HoursOfOperationOverrideId`
- **Returns (parsed)**: `DescribeHoursOfOperationOverrideResponse`
- **Returns (raw)**: `ApiResult[DescribeHoursOfOperationOverrideResponse, DescribeHoursOfOperationOverrideErrorBody]`
- **Error**: `DescribeHoursOfOperationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeHoursOfOperationOverrideResponse` | `amazon_connect/models/describe_hours_of_operation_override_response.py` |
| `DescribeHoursOfOperationOverrideErrorBody` | `amazon_connect/errors/describe_hours_of_operation_override_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.overrides.list_hours_of_operation_overrides

- **Route**: `GET /hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_hours_of_operation_overrides(instance_id: str, hours_of_operation_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListHoursOfOperationOverridesResponse`
- **Returns (raw)**: `ApiResult[ListHoursOfOperationOverridesResponse, ListHoursOfOperationOverridesErrorBody]`
- **Error**: `ListHoursOfOperationOverridesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListHoursOfOperationOverridesResponse` | `amazon_connect/models/list_hours_of_operation_overrides_response.py` |
| `ListHoursOfOperationOverridesErrorBody` | `amazon_connect/errors/list_hours_of_operation_overrides_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.overrides.update_hours_of_operation_override

- **Route**: `POST /hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_hours_of_operation_override(instance_id: str, hours_of_operation_id: str, hours_of_operation_override_id: str, *, body: HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`, `hours_of_operation_override_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `hours_of_operation_override_id` — path `HoursOfOperationOverrideId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateHoursOfOperationOverrideErrorBody]`
- **Error**: `UpdateHoursOfOperationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest` | `amazon_connect/models/hours_of_operations_overrides_hours_of_operation_override_id_request.py` |
| `HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict` | `amazon_connect/models/hours_of_operations_overrides_hours_of_operation_override_id_request.py` |
| `UpdateHoursOfOperationOverrideErrorBody` | `amazon_connect/errors/update_hours_of_operation_override_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

