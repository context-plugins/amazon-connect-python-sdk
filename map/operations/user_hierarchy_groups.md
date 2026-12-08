<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserHierarchyGroups — operations

Accessor: `client.user_hierarchy_groups` · Source: `amazon_connect/apis/user_hierarchy_groups.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_hierarchy_groups.create_user_hierarchy_group

- **Route**: `PUT /user-hierarchy-groups/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_user_hierarchy_group(instance_id: str, *, body: UserHierarchyGroupsRequest | UserHierarchyGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateUserHierarchyGroupResponse`
- **Returns (raw)**: `ApiResult[CreateUserHierarchyGroupResponse, CreateUserHierarchyGroupErrorBody]`
- **Error**: `CreateUserHierarchyGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserHierarchyGroupsRequest` | `amazon_connect/models/user_hierarchy_groups_request.py` |
| `UserHierarchyGroupsRequestDict` | `amazon_connect/models/user_hierarchy_groups_request.py` |
| `CreateUserHierarchyGroupResponse` | `amazon_connect/models/create_user_hierarchy_group_response.py` |
| `CreateUserHierarchyGroupErrorBody` | `amazon_connect/errors/create_user_hierarchy_group_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.user_hierarchy_groups.delete_user_hierarchy_group

- **Route**: `DELETE /user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_user_hierarchy_group(hierarchy_group_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `hierarchy_group_id`, `instance_id`
- **Params**: `hierarchy_group_id` — path `HierarchyGroupId` · `instance_id` — path `InstanceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteUserHierarchyGroupErrorBody]`
- **Error**: `DeleteUserHierarchyGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUserHierarchyGroupErrorBody` | `amazon_connect/errors/delete_user_hierarchy_group_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.user_hierarchy_groups.describe_user_hierarchy_group

- **Route**: `GET /user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_user_hierarchy_group(hierarchy_group_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `hierarchy_group_id`, `instance_id`
- **Params**: `hierarchy_group_id` — path `HierarchyGroupId` · `instance_id` — path `InstanceId`
- **Returns (parsed)**: `DescribeUserHierarchyGroupResponse`
- **Returns (raw)**: `ApiResult[DescribeUserHierarchyGroupResponse, DescribeUserHierarchyGroupErrorBody]`
- **Error**: `DescribeUserHierarchyGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeUserHierarchyGroupResponse` | `amazon_connect/models/describe_user_hierarchy_group_response.py` |
| `DescribeUserHierarchyGroupErrorBody` | `amazon_connect/errors/describe_user_hierarchy_group_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

