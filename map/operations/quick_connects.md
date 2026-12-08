<!-- Generated file — do not edit; regenerated with the SDK. -->

# QuickConnects — operations

Accessor: `client.quick_connects` · Source: `amazon_connect/apis/quick_connects.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.quick_connects.create_quick_connect

- **Route**: `PUT /quick-connects/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_quick_connect(instance_id: str, *, body: QuickConnectsRequest | QuickConnectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateQuickConnectResponse`
- **Returns (raw)**: `ApiResult[CreateQuickConnectResponse, CreateQuickConnectErrorBody]`
- **Error**: `CreateQuickConnectErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QuickConnectsRequest` | `amazon_connect/models/quick_connects_request.py` |
| `QuickConnectsRequestDict` | `amazon_connect/models/quick_connects_request.py` |
| `CreateQuickConnectResponse` | `amazon_connect/models/create_quick_connect_response.py` |
| `CreateQuickConnectErrorBody` | `amazon_connect/errors/create_quick_connect_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.quick_connects.delete_quick_connect

- **Route**: `DELETE /quick-connects/{InstanceId}/{QuickConnectId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_quick_connect(instance_id: str, quick_connect_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `quick_connect_id`
- **Params**: `instance_id` — path `InstanceId` · `quick_connect_id` — path `QuickConnectId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteQuickConnectErrorBody]`
- **Error**: `DeleteQuickConnectErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQuickConnectErrorBody` | `amazon_connect/errors/delete_quick_connect_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.quick_connects.describe_quick_connect

- **Route**: `GET /quick-connects/{InstanceId}/{QuickConnectId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_quick_connect(instance_id: str, quick_connect_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `quick_connect_id`
- **Params**: `instance_id` — path `InstanceId` · `quick_connect_id` — path `QuickConnectId`
- **Returns (parsed)**: `DescribeQuickConnectResponse`
- **Returns (raw)**: `ApiResult[DescribeQuickConnectResponse, DescribeQuickConnectErrorBody]`
- **Error**: `DescribeQuickConnectErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeQuickConnectResponse` | `amazon_connect/models/describe_quick_connect_response.py` |
| `DescribeQuickConnectErrorBody` | `amazon_connect/errors/describe_quick_connect_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.quick_connects.list_queue_quick_connects

- **Route**: `GET /queues/{InstanceId}/{QueueId}/quick-connects`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_queue_quick_connects(instance_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListQueueQuickConnectsResponse`
- **Returns (raw)**: `ApiResult[ListQueueQuickConnectsResponse, ListQueueQuickConnectsErrorBody]`
- **Error**: `ListQueueQuickConnectsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListQueueQuickConnectsResponse` | `amazon_connect/models/list_queue_quick_connects_response.py` |
| `ListQueueQuickConnectsErrorBody` | `amazon_connect/errors/list_queue_quick_connects_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.quick_connects.list_quick_connects

- **Route**: `GET /quick-connects/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_quick_connects(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, quick_connect_types: list[QuickConnectTypeListQuickConnectsOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `quick_connect_types` — query `QuickConnectTypes`
- **Returns (parsed)**: `ListQuickConnectsResponse`
- **Returns (raw)**: `ApiResult[ListQuickConnectsResponse, ListQuickConnectsErrorBody]`
- **Error**: `ListQuickConnectsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QuickConnectTypeListQuickConnectsOrStr` | `amazon_connect/models/enums/quick_connect_type_list_quick_connects.py` |
| `ListQuickConnectsResponse` | `amazon_connect/models/list_quick_connects_response.py` |
| `ListQuickConnectsErrorBody` | `amazon_connect/errors/list_quick_connects_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

