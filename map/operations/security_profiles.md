<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityProfiles — operations

Accessor: `client.security_profiles` · Source: `amazon_connect/apis/security_profiles.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_profiles.create_security_profile

- **Route**: `PUT /security-profiles/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_security_profile(instance_id: str, *, body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]`
- **Error**: `CreateSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfilesRequest` | `amazon_connect/models/security_profiles_request.py` |
| `SecurityProfilesRequestDict` | `amazon_connect/models/security_profiles_request.py` |
| `CreateSecurityProfileResponse` | `amazon_connect/models/create_security_profile_response.py` |
| `CreateSecurityProfileErrorBody` | `amazon_connect/errors/create_security_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.security_profiles.delete_security_profile

- **Route**: `DELETE /security-profiles/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_security_profile(instance_id: str, security_profile_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `security_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `security_profile_id` — path `SecurityProfileId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteSecurityProfileErrorBody]`
- **Error**: `DeleteSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSecurityProfileErrorBody` | `amazon_connect/errors/delete_security_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.security_profiles.describe_security_profile

- **Route**: `GET /security-profiles/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_security_profile(security_profile_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_id`, `instance_id`
- **Params**: `security_profile_id` — path `SecurityProfileId` · `instance_id` — path `InstanceId`
- **Returns (parsed)**: `DescribeSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]`
- **Error**: `DescribeSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSecurityProfileResponse` | `amazon_connect/models/describe_security_profile_response.py` |
| `DescribeSecurityProfileErrorBody` | `amazon_connect/errors/describe_security_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.security_profiles.list_security_profiles2

- **Route**: `GET /security-profiles-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profiles2(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityProfilesResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfilesResponse, ListSecurityProfiles2ErrorBody]`
- **Error**: `ListSecurityProfiles2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfilesResponse` | `amazon_connect/models/list_security_profiles_response.py` |
| `ListSecurityProfiles2ErrorBody` | `amazon_connect/errors/list_security_profiles2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.security_profiles.update_security_profile

- **Route**: `POST /security-profiles/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_security_profile(security_profile_id: str, instance_id: str, *, body: SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_id`, `instance_id`
- **Params**: `security_profile_id` — path `SecurityProfileId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateSecurityProfileErrorBody]`
- **Error**: `UpdateSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfilesRequestUpdateSecurityProfile` | `amazon_connect/models/security_profiles_request_update_security_profile.py` |
| `SecurityProfilesRequestUpdateSecurityProfileDict` | `amazon_connect/models/security_profiles_request_update_security_profile.py` |
| `UpdateSecurityProfileErrorBody` | `amazon_connect/errors/update_security_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.security_profiles.update_user_security_profiles

- **Route**: `POST /users/{InstanceId}/{UserId}/security-profiles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_security_profiles(user_id: str, instance_id: str, *, body: UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserSecurityProfilesErrorBody]`
- **Error**: `UpdateUserSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersSecurityProfilesRequest` | `amazon_connect/models/users_security_profiles_request.py` |
| `UsersSecurityProfilesRequestDict` | `amazon_connect/models/users_security_profiles_request.py` |
| `UpdateUserSecurityProfilesErrorBody` | `amazon_connect/errors/update_user_security_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

