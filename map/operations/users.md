<!-- Generated file — do not edit; regenerated with the SDK. -->

# Users — operations

Accessor: `client.users` · Source: `amazon_connect/apis/users.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.users.associate_traffic_distribution_group_user

- **Route**: `PUT /traffic-distribution-group/{TrafficDistributionGroupId}/user`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_traffic_distribution_group_user(traffic_distribution_group_id: str, *, body: TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `traffic_distribution_group_id`
- **Params**: `traffic_distribution_group_id` — path `TrafficDistributionGroupId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateTrafficDistributionGroupUserErrorBody]`
- **Error**: `AssociateTrafficDistributionGroupUserErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrafficDistributionGroupUserRequest` | `amazon_connect/models/traffic_distribution_group_user_request.py` |
| `TrafficDistributionGroupUserRequestDict` | `amazon_connect/models/traffic_distribution_group_user_request.py` |
| `AssociateTrafficDistributionGroupUserErrorBody` | `amazon_connect/errors/associate_traffic_distribution_group_user_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.create_user

- **Route**: `PUT /users/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_user(instance_id: str, *, body: UsersRequest | UsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateUserResponse`
- **Returns (raw)**: `ApiResult[CreateUserResponse, CreateUserErrorBody]`
- **Error**: `CreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersRequest` | `amazon_connect/models/users_request.py` |
| `UsersRequestDict` | `amazon_connect/models/users_request.py` |
| `CreateUserResponse` | `amazon_connect/models/create_user_response.py` |
| `CreateUserErrorBody` | `amazon_connect/errors/create_user_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.delete_user

- **Route**: `DELETE /users/{InstanceId}/{UserId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_user(instance_id: str, user_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `user_id` — path `UserId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteUserErrorBody` | `amazon_connect/errors/delete_user_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.describe_user

- **Route**: `GET /users/{InstanceId}/{UserId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_user(user_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId`
- **Returns (parsed)**: `DescribeUserResponse`
- **Returns (raw)**: `ApiResult[DescribeUserResponse, DescribeUserErrorBody]`
- **Error**: `DescribeUserErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeUserResponse` | `amazon_connect/models/describe_user_response.py` |
| `DescribeUserErrorBody` | `amazon_connect/errors/describe_user_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.disassociate_traffic_distribution_group_user

- **Route**: `DELETE /traffic-distribution-group/{TrafficDistributionGroupId}/user`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_traffic_distribution_group_user(traffic_distribution_group_id: str, user_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `traffic_distribution_group_id`, `user_id`, `instance_id`
- **Params**: `traffic_distribution_group_id` — path `TrafficDistributionGroupId` · `user_id` — query `UserId` · `instance_id` — query `InstanceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateTrafficDistributionGroupUserErrorBody]`
- **Error**: `DisassociateTrafficDistributionGroupUserErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateTrafficDistributionGroupUserErrorBody` | `amazon_connect/errors/disassociate_traffic_distribution_group_user_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.get_federation_token2

- **Route**: `GET /user/federate/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_federation_token2(instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId`
- **Returns (parsed)**: `GetFederationTokenResponse`
- **Returns (raw)**: `ApiResult[GetFederationTokenResponse, GetFederationToken2ErrorBody]`
- **Error**: `GetFederationToken2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFederationTokenResponse` | `amazon_connect/models/get_federation_token_response.py` |
| `GetFederationToken2ErrorBody` | `amazon_connect/errors/get_federation_token2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.list_traffic_distribution_group_users

- **Route**: `GET /traffic-distribution-group/{TrafficDistributionGroupId}/user`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_traffic_distribution_group_users(traffic_distribution_group_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `traffic_distribution_group_id`
- **Params**: `traffic_distribution_group_id` — path `TrafficDistributionGroupId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListTrafficDistributionGroupUsersResponse`
- **Returns (raw)**: `ApiResult[ListTrafficDistributionGroupUsersResponse, ListTrafficDistributionGroupUsersErrorBody]`
- **Error**: `ListTrafficDistributionGroupUsersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTrafficDistributionGroupUsersResponse` | `amazon_connect/models/list_traffic_distribution_group_users_response.py` |
| `ListTrafficDistributionGroupUsersErrorBody` | `amazon_connect/errors/list_traffic_distribution_group_users_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.list_users2

- **Route**: `GET /users-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_users2(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListUsersResponse`
- **Returns (raw)**: `ApiResult[ListUsersResponse, ListUsers2ErrorBody]`
- **Error**: `ListUsers2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUsersResponse` | `amazon_connect/models/list_users_response.py` |
| `ListUsers2ErrorBody` | `amazon_connect/errors/list_users2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.put_user_status

- **Route**: `PUT /users/{InstanceId}/{UserId}/status`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_user_status(user_id: str, instance_id: str, *, body: UsersStatusRequest | UsersStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutUserStatusErrorBody]`
- **Error**: `PutUserStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersStatusRequest` | `amazon_connect/models/users_status_request.py` |
| `UsersStatusRequestDict` | `amazon_connect/models/users_status_request.py` |
| `PutUserStatusErrorBody` | `amazon_connect/errors/put_user_status_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.update_user_identity_info

- **Route**: `POST /users/{InstanceId}/{UserId}/identity-info`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_identity_info(user_id: str, instance_id: str, *, body: UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserIdentityInfoErrorBody]`
- **Error**: `UpdateUserIdentityInfoErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersIdentityInfoRequest` | `amazon_connect/models/users_identity_info_request.py` |
| `UsersIdentityInfoRequestDict` | `amazon_connect/models/users_identity_info_request.py` |
| `UpdateUserIdentityInfoErrorBody` | `amazon_connect/errors/update_user_identity_info_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.users.update_user_routing_profile2

- **Route**: `POST /users/{InstanceId}/{UserId}/routing-profile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_routing_profile2(user_id: str, instance_id: str, *, body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserRoutingProfile2ErrorBody]`
- **Error**: `UpdateUserRoutingProfile2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersRoutingProfileRequest` | `amazon_connect/models/users_routing_profile_request.py` |
| `UsersRoutingProfileRequestDict` | `amazon_connect/models/users_routing_profile_request.py` |
| `UpdateUserRoutingProfile2ErrorBody` | `amazon_connect/errors/update_user_routing_profile2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

