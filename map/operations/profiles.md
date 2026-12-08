<!-- Generated file — do not edit; regenerated with the SDK. -->

# Profiles — operations

Accessor: `client.profiles` · Source: `amazon_connect/apis/profiles.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.profiles.add_profile_key

- **Route**: `POST /domains/{DomainName}/profiles/keys`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def add_profile_key(domain_name: str, *, body: DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `AddProfileKeyResponse`
- **Returns (raw)**: `ApiResult[AddProfileKeyResponse, AddProfileKeyErrorBody]`
- **Error**: `AddProfileKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesKeysRequest` | `amazon_connect/models/domains_profiles_keys_request.py` |
| `DomainsProfilesKeysRequestDict` | `amazon_connect/models/domains_profiles_keys_request.py` |
| `AddProfileKeyResponse` | `amazon_connect/models/add_profile_key_response.py` |
| `AddProfileKeyErrorBody` | `amazon_connect/errors/add_profile_key_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.batch_put_profile_object

- **Route**: `PUT /domains/{DomainName}/profiles/objects/batch-put-profile-object`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def batch_put_profile_object(domain_name: str, *, body: DomainsProfilesObjectsBatchPutProfileObjectRequest | DomainsProfilesObjectsBatchPutProfileObjectRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `BatchPutProfileObjectResponse`
- **Returns (raw)**: `ApiResult[BatchPutProfileObjectResponse, BatchPutProfileObjectErrorBody]`
- **Error**: `BatchPutProfileObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesObjectsBatchPutProfileObjectRequest` | `amazon_connect/models/domains_profiles_objects_batch_put_profile_object_request.py` |
| `DomainsProfilesObjectsBatchPutProfileObjectRequestDict` | `amazon_connect/models/domains_profiles_objects_batch_put_profile_object_request.py` |
| `BatchPutProfileObjectResponse` | `amazon_connect/models/batch_put_profile_object_response.py` |
| `BatchPutProfileObjectErrorBody` | `amazon_connect/errors/batch_put_profile_object_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.create_profile

- **Route**: `POST /domains/{DomainName}/profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_profile(domain_name: str, *, body: DomainsProfilesRequest | DomainsProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CreateProfileResponse`
- **Returns (raw)**: `ApiResult[CreateProfileResponse, CreateProfileErrorBody]`
- **Error**: `CreateProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesRequest` | `amazon_connect/models/domains_profiles_request.py` |
| `DomainsProfilesRequestDict` | `amazon_connect/models/domains_profiles_request.py` |
| `CreateProfileResponse` | `amazon_connect/models/create_profile_response.py` |
| `CreateProfileErrorBody` | `amazon_connect/errors/create_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.delete_profile

- **Route**: `POST /domains/{DomainName}/profiles/delete`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_profile(domain_name: str, *, body: CreateProfileResponse | CreateProfileResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `DeleteProfileResponse`
- **Returns (raw)**: `ApiResult[DeleteProfileResponse, DeleteProfileErrorBody]`
- **Error**: `DeleteProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateProfileResponse` | `amazon_connect/models/create_profile_response.py` |
| `CreateProfileResponseDict` | `amazon_connect/models/create_profile_response.py` |
| `DeleteProfileResponse` | `amazon_connect/models/delete_profile_response.py` |
| `DeleteProfileErrorBody` | `amazon_connect/errors/delete_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.delete_profile_key

- **Route**: `POST /domains/{DomainName}/profiles/keys/delete`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_profile_key(domain_name: str, *, body: DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `DeleteProfileKeyResponse`
- **Returns (raw)**: `ApiResult[DeleteProfileKeyResponse, DeleteProfileKeyErrorBody]`
- **Error**: `DeleteProfileKeyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesKeysDeleteRequest` | `amazon_connect/models/domains_profiles_keys_delete_request.py` |
| `DomainsProfilesKeysDeleteRequestDict` | `amazon_connect/models/domains_profiles_keys_delete_request.py` |
| `DeleteProfileKeyResponse` | `amazon_connect/models/delete_profile_key_response.py` |
| `DeleteProfileKeyErrorBody` | `amazon_connect/errors/delete_profile_key_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.delete_profile_object

- **Route**: `POST /domains/{DomainName}/profiles/objects/delete`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_profile_object(domain_name: str, *, body: DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `DeleteProfileObjectResponse`
- **Returns (raw)**: `ApiResult[DeleteProfileObjectResponse, DeleteProfileObjectErrorBody]`
- **Error**: `DeleteProfileObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesObjectsDeleteRequest` | `amazon_connect/models/domains_profiles_objects_delete_request.py` |
| `DomainsProfilesObjectsDeleteRequestDict` | `amazon_connect/models/domains_profiles_objects_delete_request.py` |
| `DeleteProfileObjectResponse` | `amazon_connect/models/delete_profile_object_response.py` |
| `DeleteProfileObjectErrorBody` | `amazon_connect/errors/delete_profile_object_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.list_profile_history_records

- **Route**: `POST /domains/{DomainName}/profiles/history-records`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_profile_history_records(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, body: DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results` · `body` — JSON body
- **Returns (parsed)**: `ListProfileHistoryRecordsResponse`
- **Returns (raw)**: `ApiResult[ListProfileHistoryRecordsResponse, ListProfileHistoryRecordsErrorBody]`
- **Error**: `ListProfileHistoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesHistoryRecordsRequest` | `amazon_connect/models/domains_profiles_history_records_request.py` |
| `DomainsProfilesHistoryRecordsRequestDict` | `amazon_connect/models/domains_profiles_history_records_request.py` |
| `ListProfileHistoryRecordsResponse` | `amazon_connect/models/list_profile_history_records_response.py` |
| `ListProfileHistoryRecordsErrorBody` | `amazon_connect/errors/list_profile_history_records_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.list_profile_objects

- **Route**: `POST /domains/{DomainName}/profiles/objects`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_profile_objects(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, body: DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results` · `body` — JSON body
- **Returns (parsed)**: `ListProfileObjectsResponse`
- **Returns (raw)**: `ApiResult[ListProfileObjectsResponse, ListProfileObjectsErrorBody]`
- **Error**: `ListProfileObjectsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesObjectsRequest` | `amazon_connect/models/domains_profiles_objects_request.py` |
| `DomainsProfilesObjectsRequestDict` | `amazon_connect/models/domains_profiles_objects_request.py` |
| `ListProfileObjectsResponse` | `amazon_connect/models/list_profile_objects_response.py` |
| `ListProfileObjectsErrorBody` | `amazon_connect/errors/list_profile_objects_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.list_rule_based_matches

- **Route**: `GET /domains/{DomainName}/profiles/ruleBasedMatches`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_rule_based_matches(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListRuleBasedMatchesResponse`
- **Returns (raw)**: `ApiResult[ListRuleBasedMatchesResponse, ListRuleBasedMatchesErrorBody]`
- **Error**: `ListRuleBasedMatchesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRuleBasedMatchesResponse` | `amazon_connect/models/list_rule_based_matches_response.py` |
| `ListRuleBasedMatchesErrorBody` | `amazon_connect/errors/list_rule_based_matches_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.merge_profiles

- **Route**: `POST /domains/{DomainName}/profiles/objects/merge`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def merge_profiles(domain_name: str, *, body: DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `MergeProfilesResponse`
- **Returns (raw)**: `ApiResult[MergeProfilesResponse, MergeProfilesErrorBody]`
- **Error**: `MergeProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesObjectsMergeRequest` | `amazon_connect/models/domains_profiles_objects_merge_request.py` |
| `DomainsProfilesObjectsMergeRequestDict` | `amazon_connect/models/domains_profiles_objects_merge_request.py` |
| `MergeProfilesResponse` | `amazon_connect/models/merge_profiles_response.py` |
| `MergeProfilesErrorBody` | `amazon_connect/errors/merge_profiles_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.put_profile_object

- **Route**: `PUT /domains/{DomainName}/profiles/objects`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_profile_object(domain_name: str, *, body: DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `PutProfileObjectResponse`
- **Returns (raw)**: `ApiResult[PutProfileObjectResponse, PutProfileObjectErrorBody]`
- **Error**: `PutProfileObjectErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesObjectsRequestPutProfileObject` | `amazon_connect/models/domains_profiles_objects_request_put_profile_object.py` |
| `DomainsProfilesObjectsRequestPutProfileObjectDict` | `amazon_connect/models/domains_profiles_objects_request_put_profile_object.py` |
| `PutProfileObjectResponse` | `amazon_connect/models/put_profile_object_response.py` |
| `PutProfileObjectErrorBody` | `amazon_connect/errors/put_profile_object_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.search_profiles

- **Route**: `POST /domains/{DomainName}/profiles/search`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def search_profiles(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, body: DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results` · `body` — JSON body
- **Returns (parsed)**: `SearchProfilesResponse`
- **Returns (raw)**: `ApiResult[SearchProfilesResponse, SearchProfilesErrorBody]`
- **Error**: `SearchProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesSearchRequest` | `amazon_connect/models/domains_profiles_search_request.py` |
| `DomainsProfilesSearchRequestDict` | `amazon_connect/models/domains_profiles_search_request.py` |
| `SearchProfilesResponse` | `amazon_connect/models/search_profiles_response.py` |
| `SearchProfilesErrorBody` | `amazon_connect/errors/search_profiles_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.profiles.update_profile

- **Route**: `PUT /domains/{DomainName}/profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_profile(domain_name: str, *, body: DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `UpdateProfileResponse`
- **Returns (raw)**: `ApiResult[UpdateProfileResponse, UpdateProfileErrorBody]`
- **Error**: `UpdateProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesRequestUpdateProfile` | `amazon_connect/models/domains_profiles_request_update_profile.py` |
| `DomainsProfilesRequestUpdateProfileDict` | `amazon_connect/models/domains_profiles_request_update_profile.py` |
| `UpdateProfileResponse` | `amazon_connect/models/update_profile_response.py` |
| `UpdateProfileErrorBody` | `amazon_connect/errors/update_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

