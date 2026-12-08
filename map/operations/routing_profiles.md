<!-- Generated file — do not edit; regenerated with the SDK. -->

# RoutingProfiles — operations

Accessor: `client.routing_profiles` · Source: `amazon_connect/apis/routing_profiles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.routing_profiles.create_routing_profile

- **Route**: `PUT /routing-profiles/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_routing_profile(instance_id: str, *, body: RoutingProfilesRequest | RoutingProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateRoutingProfileResponse`
- **Returns (raw)**: `ApiResult[CreateRoutingProfileResponse, CreateRoutingProfileErrorBody]`
- **Error**: `CreateRoutingProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesRequest` | `amazon_connect/models/routing_profiles_request.py` |
| `RoutingProfilesRequestDict` | `amazon_connect/models/routing_profiles_request.py` |
| `CreateRoutingProfileResponse` | `amazon_connect/models/create_routing_profile_response.py` |
| `CreateRoutingProfileErrorBody` | `amazon_connect/errors/create_routing_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.routing_profiles.delete_routing_profile

- **Route**: `DELETE /routing-profiles/{InstanceId}/{RoutingProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_routing_profile(instance_id: str, routing_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRoutingProfileErrorBody]`
- **Error**: `DeleteRoutingProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRoutingProfileErrorBody` | `amazon_connect/errors/delete_routing_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.routing_profiles.describe_routing_profile

- **Route**: `GET /routing-profiles/{InstanceId}/{RoutingProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_routing_profile(instance_id: str, routing_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId`
- **Returns (parsed)**: `DescribeRoutingProfileResponse`
- **Returns (raw)**: `ApiResult[DescribeRoutingProfileResponse, DescribeRoutingProfileErrorBody]`
- **Error**: `DescribeRoutingProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRoutingProfileResponse` | `amazon_connect/models/describe_routing_profile_response.py` |
| `DescribeRoutingProfileErrorBody` | `amazon_connect/errors/describe_routing_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.routing_profiles.list_routing_profiles2

- **Route**: `GET /routing-profiles-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_routing_profiles2(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRoutingProfilesResponse`
- **Returns (raw)**: `ApiResult[ListRoutingProfilesResponse, ListRoutingProfiles2ErrorBody]`
- **Error**: `ListRoutingProfiles2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoutingProfilesResponse` | `amazon_connect/models/list_routing_profiles_response.py` |
| `ListRoutingProfiles2ErrorBody` | `amazon_connect/errors/list_routing_profiles2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.routing_profiles.update_user_routing_profile

- **Route**: `POST /users/{InstanceId}/{UserId}/routing-profile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_routing_profile(user_id: str, instance_id: str, *, body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserRoutingProfileErrorBody]`
- **Error**: `UpdateUserRoutingProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersRoutingProfileRequest` | `amazon_connect/models/users_routing_profile_request.py` |
| `UsersRoutingProfileRequestDict` | `amazon_connect/models/users_routing_profile_request.py` |
| `UpdateUserRoutingProfileErrorBody` | `amazon_connect/errors/update_user_routing_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

