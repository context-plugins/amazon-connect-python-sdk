<!-- Generated file — do not edit; regenerated with the SDK. -->

# EmailAddresses — operations

Accessor: `client.email_addresses` · Source: `amazon_connect/apis/email_addresses.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.email_addresses.create_email_address

- **Route**: `PUT /email-addresses/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_email_address(instance_id: str, *, body: EmailAddressesRequest | EmailAddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateEmailAddressResponse`
- **Returns (raw)**: `ApiResult[CreateEmailAddressResponse, CreateEmailAddressErrorBody]`
- **Error**: `CreateEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EmailAddressesRequest` | `amazon_connect/models/email_addresses_request.py` |
| `EmailAddressesRequestDict` | `amazon_connect/models/email_addresses_request.py` |
| `CreateEmailAddressResponse` | `amazon_connect/models/create_email_address_response.py` |
| `CreateEmailAddressErrorBody` | `amazon_connect/errors/create_email_address_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.email_addresses.delete_email_address

- **Route**: `DELETE /email-addresses/{InstanceId}/{EmailAddressId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_email_address(instance_id: str, email_address_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `email_address_id`
- **Params**: `instance_id` — path `InstanceId` · `email_address_id` — path `EmailAddressId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEmailAddressErrorBody]`
- **Error**: `DeleteEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEmailAddressErrorBody` | `amazon_connect/errors/delete_email_address_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.email_addresses.describe_email_address

- **Route**: `GET /email-addresses/{InstanceId}/{EmailAddressId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_email_address(instance_id: str, email_address_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `email_address_id`
- **Params**: `instance_id` — path `InstanceId` · `email_address_id` — path `EmailAddressId`
- **Returns (parsed)**: `DescribeEmailAddressResponse`
- **Returns (raw)**: `ApiResult[DescribeEmailAddressResponse, DescribeEmailAddressErrorBody]`
- **Error**: `DescribeEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEmailAddressResponse` | `amazon_connect/models/describe_email_address_response.py` |
| `DescribeEmailAddressErrorBody` | `amazon_connect/errors/describe_email_address_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.email_addresses.list_queue_email_addresses

- **Route**: `GET /queues/{InstanceId}/{QueueId}/email-addresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_queue_email_addresses(instance_id: str, queue_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListQueueEmailAddressesResponse`
- **Returns (raw)**: `ApiResult[ListQueueEmailAddressesResponse, ListQueueEmailAddressesErrorBody]`
- **Error**: `ListQueueEmailAddressesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListQueueEmailAddressesResponse` | `amazon_connect/models/list_queue_email_addresses_response.py` |
| `ListQueueEmailAddressesErrorBody` | `amazon_connect/errors/list_queue_email_addresses_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.email_addresses.update_email_address_metadata

- **Route**: `POST /email-addresses/{InstanceId}/{EmailAddressId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_email_address_metadata(instance_id: str, email_address_id: str, *, body: EmailAddressesRequestUpdateEmailAddressMetadata | EmailAddressesRequestUpdateEmailAddressMetadataDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `email_address_id`
- **Params**: `instance_id` — path `InstanceId` · `email_address_id` — path `EmailAddressId` · `body` — JSON body
- **Returns (parsed)**: `UpdateEmailAddressMetadataResponse`
- **Returns (raw)**: `ApiResult[UpdateEmailAddressMetadataResponse, UpdateEmailAddressMetadataErrorBody]`
- **Error**: `UpdateEmailAddressMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EmailAddressesRequestUpdateEmailAddressMetadata` | `amazon_connect/models/email_addresses_request_update_email_address_metadata.py` |
| `EmailAddressesRequestUpdateEmailAddressMetadataDict` | `amazon_connect/models/email_addresses_request_update_email_address_metadata.py` |
| `UpdateEmailAddressMetadataResponse` | `amazon_connect/models/update_email_address_metadata_response.py` |
| `UpdateEmailAddressMetadataErrorBody` | `amazon_connect/errors/update_email_address_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

