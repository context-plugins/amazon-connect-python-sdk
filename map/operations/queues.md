<!-- Generated file — do not edit; regenerated with the SDK. -->

# Queues — operations

Accessor: `client.queues` · Source: `amazon_connect/apis/queues.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queues.create_queue

- **Route**: `PUT /queues/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_queue(instance_id: str, *, body: QueuesRequest | QueuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateQueueResponse`
- **Returns (raw)**: `ApiResult[CreateQueueResponse, CreateQueueErrorBody]`
- **Error**: `CreateQueueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesRequest` | `amazon_connect/models/queues_request.py` |
| `QueuesRequestDict` | `amazon_connect/models/queues_request.py` |
| `CreateQueueResponse` | `amazon_connect/models/create_queue_response.py` |
| `CreateQueueErrorBody` | `amazon_connect/errors/create_queue_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.queues.delete_queue

- **Route**: `DELETE /queues/{InstanceId}/{QueueId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_queue(instance_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteQueueErrorBody]`
- **Error**: `DeleteQueueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQueueErrorBody` | `amazon_connect/errors/delete_queue_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.queues.describe_queue

- **Route**: `GET /queues/{InstanceId}/{QueueId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_queue(instance_id: str, queue_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId`
- **Returns (parsed)**: `DescribeQueueResponse`
- **Returns (raw)**: `ApiResult[DescribeQueueResponse, DescribeQueueErrorBody]`
- **Error**: `DescribeQueueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeQueueResponse` | `amazon_connect/models/describe_queue_response.py` |
| `DescribeQueueErrorBody` | `amazon_connect/errors/describe_queue_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.queues.list_queues2

- **Route**: `GET /queues-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_queues2(instance_id: str, *, queue_types: list[QueueTypeListQueuesOrStr] | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_types` — query `queueTypes` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListQueuesResponse`
- **Returns (raw)**: `ApiResult[ListQueuesResponse, ListQueues2ErrorBody]`
- **Error**: `ListQueues2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueueTypeListQueuesOrStr` | `amazon_connect/models/enums/queue_type_list_queues.py` |
| `ListQueuesResponse` | `amazon_connect/models/list_queues_response.py` |
| `ListQueues2ErrorBody` | `amazon_connect/errors/list_queues2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.queues.list_routing_profile_queues

- **Route**: `GET /routing-profiles/{InstanceId}/{RoutingProfileId}/queues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_routing_profile_queues(instance_id: str, routing_profile_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRoutingProfileQueuesResponse`
- **Returns (raw)**: `ApiResult[ListRoutingProfileQueuesResponse, ListRoutingProfileQueuesErrorBody]`
- **Error**: `ListRoutingProfileQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoutingProfileQueuesResponse` | `amazon_connect/models/list_routing_profile_queues_response.py` |
| `ListRoutingProfileQueuesErrorBody` | `amazon_connect/errors/list_routing_profile_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.queues.update_routing_profile_queues

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/queues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_routing_profile_queues(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesQueuesRequest | RoutingProfilesQueuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRoutingProfileQueuesErrorBody]`
- **Error**: `UpdateRoutingProfileQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesQueuesRequest` | `amazon_connect/models/routing_profiles_queues_request.py` |
| `RoutingProfilesQueuesRequestDict` | `amazon_connect/models/routing_profiles_queues_request.py` |
| `UpdateRoutingProfileQueuesErrorBody` | `amazon_connect/errors/update_routing_profile_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

