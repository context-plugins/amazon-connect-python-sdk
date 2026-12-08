<!-- Generated file — do not edit; regenerated with the SDK. -->

# HoursOfOperations — operations

Accessor: `client.hours_of_operations` · Source: `amazon_connect/apis/hours_of_operations.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hours_of_operations.create_hours_of_operation

- **Route**: `PUT /hours-of-operations/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_hours_of_operation(instance_id: str, *, body: HoursOfOperationsRequest | HoursOfOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateHoursOfOperationResponse`
- **Returns (raw)**: `ApiResult[CreateHoursOfOperationResponse, CreateHoursOfOperationErrorBody]`
- **Error**: `CreateHoursOfOperationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HoursOfOperationsRequest` | `amazon_connect/models/hours_of_operations_request.py` |
| `HoursOfOperationsRequestDict` | `amazon_connect/models/hours_of_operations_request.py` |
| `CreateHoursOfOperationResponse` | `amazon_connect/models/create_hours_of_operation_response.py` |
| `CreateHoursOfOperationErrorBody` | `amazon_connect/errors/create_hours_of_operation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.hours_of_operations.delete_hours_of_operation

- **Route**: `DELETE /hours-of-operations/{InstanceId}/{HoursOfOperationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_hours_of_operation(instance_id: str, hours_of_operation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteHoursOfOperationErrorBody]`
- **Error**: `DeleteHoursOfOperationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteHoursOfOperationErrorBody` | `amazon_connect/errors/delete_hours_of_operation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.hours_of_operations.describe_hours_of_operation

- **Route**: `GET /hours-of-operations/{InstanceId}/{HoursOfOperationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_hours_of_operation(instance_id: str, hours_of_operation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId`
- **Returns (parsed)**: `DescribeHoursOfOperationResponse`
- **Returns (raw)**: `ApiResult[DescribeHoursOfOperationResponse, DescribeHoursOfOperationErrorBody]`
- **Error**: `DescribeHoursOfOperationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeHoursOfOperationResponse` | `amazon_connect/models/describe_hours_of_operation_response.py` |
| `DescribeHoursOfOperationErrorBody` | `amazon_connect/errors/describe_hours_of_operation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.hours_of_operations.list_hours_of_operations

- **Route**: `GET /hours-of-operations-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_hours_of_operations(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListHoursOfOperationsResponse`
- **Returns (raw)**: `ApiResult[ListHoursOfOperationsResponse, ListHoursOfOperationsErrorBody]`
- **Error**: `ListHoursOfOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListHoursOfOperationsResponse` | `amazon_connect/models/list_hours_of_operations_response.py` |
| `ListHoursOfOperationsErrorBody` | `amazon_connect/errors/list_hours_of_operations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.hours_of_operations.update_hours_of_operation

- **Route**: `POST /hours-of-operations/{InstanceId}/{HoursOfOperationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_hours_of_operation(instance_id: str, hours_of_operation_id: str, *, body: HoursOfOperationsRequestUpdateHoursOfOperation | HoursOfOperationsRequestUpdateHoursOfOperationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateHoursOfOperationErrorBody]`
- **Error**: `UpdateHoursOfOperationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HoursOfOperationsRequestUpdateHoursOfOperation` | `amazon_connect/models/hours_of_operations_request_update_hours_of_operation.py` |
| `HoursOfOperationsRequestUpdateHoursOfOperationDict` | `amazon_connect/models/hours_of_operations_request_update_hours_of_operation.py` |
| `UpdateHoursOfOperationErrorBody` | `amazon_connect/errors/update_hours_of_operation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.hours_of_operations.update_queue_hours_of_operation

- **Route**: `POST /queues/{InstanceId}/{QueueId}/hours-of-operation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_queue_hours_of_operation(instance_id: str, queue_id: str, *, body: QueuesHoursOfOperationRequest | QueuesHoursOfOperationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQueueHoursOfOperationErrorBody]`
- **Error**: `UpdateQueueHoursOfOperationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesHoursOfOperationRequest` | `amazon_connect/models/queues_hours_of_operation_request.py` |
| `QueuesHoursOfOperationRequestDict` | `amazon_connect/models/queues_hours_of_operation_request.py` |
| `UpdateQueueHoursOfOperationErrorBody` | `amazon_connect/errors/update_queue_hours_of_operation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

