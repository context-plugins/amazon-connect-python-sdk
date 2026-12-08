<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrafficDistributionGroupApi — operations

Accessor: `client.traffic_distribution_group_api` · Source: `amazon_connect/apis/traffic_distribution_group_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traffic_distribution_group_api.create_traffic_distribution_group

- **Route**: `PUT /traffic-distribution-group`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_traffic_distribution_group(*, body: TrafficDistributionGroupRequest | TrafficDistributionGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTrafficDistributionGroupResponse`
- **Returns (raw)**: `ApiResult[CreateTrafficDistributionGroupResponse, CreateTrafficDistributionGroupErrorBody]`
- **Error**: `CreateTrafficDistributionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrafficDistributionGroupRequest` | `amazon_connect/models/traffic_distribution_group_request.py` |
| `TrafficDistributionGroupRequestDict` | `amazon_connect/models/traffic_distribution_group_request.py` |
| `CreateTrafficDistributionGroupResponse` | `amazon_connect/models/create_traffic_distribution_group_response.py` |
| `CreateTrafficDistributionGroupErrorBody` | `amazon_connect/errors/create_traffic_distribution_group_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.traffic_distribution_group_api.delete_traffic_distribution_group

- **Route**: `DELETE /traffic-distribution-group/{TrafficDistributionGroupId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_traffic_distribution_group(traffic_distribution_group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `traffic_distribution_group_id`
- **Params**: `traffic_distribution_group_id` — path `TrafficDistributionGroupId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTrafficDistributionGroupErrorBody]`
- **Error**: `DeleteTrafficDistributionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTrafficDistributionGroupErrorBody` | `amazon_connect/errors/delete_traffic_distribution_group_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.traffic_distribution_group_api.describe_traffic_distribution_group

- **Route**: `GET /traffic-distribution-group/{TrafficDistributionGroupId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_traffic_distribution_group(traffic_distribution_group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `traffic_distribution_group_id`
- **Params**: `traffic_distribution_group_id` — path `TrafficDistributionGroupId`
- **Returns (parsed)**: `DescribeTrafficDistributionGroupResponse`
- **Returns (raw)**: `ApiResult[DescribeTrafficDistributionGroupResponse, DescribeTrafficDistributionGroupErrorBody]`
- **Error**: `DescribeTrafficDistributionGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeTrafficDistributionGroupResponse` | `amazon_connect/models/describe_traffic_distribution_group_response.py` |
| `DescribeTrafficDistributionGroupErrorBody` | `amazon_connect/errors/describe_traffic_distribution_group_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.traffic_distribution_group_api.list_traffic_distribution_groups2

- **Route**: `GET /traffic-distribution-groups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_traffic_distribution_groups2(*, max_results: int | None = None, next_token: str | None = None, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `instance_id` — query `instanceId`
- **Returns (parsed)**: `ListTrafficDistributionGroupsResponse`
- **Returns (raw)**: `ApiResult[ListTrafficDistributionGroupsResponse, ListTrafficDistributionGroups2ErrorBody]`
- **Error**: `ListTrafficDistributionGroups2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTrafficDistributionGroupsResponse` | `amazon_connect/models/list_traffic_distribution_groups_response.py` |
| `ListTrafficDistributionGroups2ErrorBody` | `amazon_connect/errors/list_traffic_distribution_groups2_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

