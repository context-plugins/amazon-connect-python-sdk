<!-- Generated file — do not edit; regenerated with the SDK. -->

# Instances — operations

Accessor: `client.instances` · Source: `amazon_connect/apis/instances.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instances.create_instance

- **Route**: `PUT /instance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance(*, body: InstanceRequest | InstanceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateInstanceResponse`
- **Returns (raw)**: `ApiResult[CreateInstanceResponse, CreateInstanceErrorBody]`
- **Error**: `CreateInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceRequest` | `amazon_connect/models/instance_request.py` |
| `InstanceRequestDict` | `amazon_connect/models/instance_request.py` |
| `CreateInstanceResponse` | `amazon_connect/models/create_instance_response.py` |
| `CreateInstanceErrorBody` | `amazon_connect/errors/create_instance_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.instances.delete_instance

- **Route**: `DELETE /instance/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_instance(instance_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteInstanceErrorBody]`
- **Error**: `DeleteInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInstanceErrorBody` | `amazon_connect/errors/delete_instance_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.instances.describe_instance

- **Route**: `GET /instance/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance(instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId`
- **Returns (parsed)**: `DescribeInstanceResponse`
- **Returns (raw)**: `ApiResult[DescribeInstanceResponse, DescribeInstanceErrorBody]`
- **Error**: `DescribeInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeInstanceResponse` | `amazon_connect/models/describe_instance_response.py` |
| `DescribeInstanceErrorBody` | `amazon_connect/errors/describe_instance_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.instances.list_instances

- **Route**: `GET /instance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instances(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListInstancesResponse`
- **Returns (raw)**: `ApiResult[ListInstancesResponse, ListInstancesErrorBody]`
- **Error**: `ListInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInstancesResponse` | `amazon_connect/models/list_instances_response.py` |
| `ListInstancesErrorBody` | `amazon_connect/errors/list_instances_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

