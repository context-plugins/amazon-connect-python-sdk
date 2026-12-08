<!-- Generated file — do not edit; regenerated with the SDK. -->

# PhoneNumber — operations

Accessor: `client.phone_number` · Source: `amazon_connect/apis/phone_number.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.phone_number.claim_phone_number

- **Route**: `POST /phone-number/claim`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def claim_phone_number(*, body: PhoneNumberClaimRequest | PhoneNumberClaimRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ClaimPhoneNumberResponse`
- **Returns (raw)**: `ApiResult[ClaimPhoneNumberResponse, ClaimPhoneNumberErrorBody]`
- **Error**: `ClaimPhoneNumberErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberClaimRequest` | `amazon_connect/models/phone_number_claim_request.py` |
| `PhoneNumberClaimRequestDict` | `amazon_connect/models/phone_number_claim_request.py` |
| `ClaimPhoneNumberResponse` | `amazon_connect/models/claim_phone_number_response.py` |
| `ClaimPhoneNumberErrorBody` | `amazon_connect/errors/claim_phone_number_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.phone_number.describe_phone_number

- **Route**: `GET /phone-number/{PhoneNumberId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_phone_number(phone_number_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number_id`
- **Params**: `phone_number_id` — path `PhoneNumberId`
- **Returns (parsed)**: `DescribePhoneNumberResponse`
- **Returns (raw)**: `ApiResult[DescribePhoneNumberResponse, DescribePhoneNumberErrorBody]`
- **Error**: `DescribePhoneNumberErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePhoneNumberResponse` | `amazon_connect/models/describe_phone_number_response.py` |
| `DescribePhoneNumberErrorBody` | `amazon_connect/errors/describe_phone_number_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.phone_number.import_phone_number

- **Route**: `POST /phone-number/import`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def import_phone_number(*, body: PhoneNumberImportRequest | PhoneNumberImportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ImportPhoneNumberResponse`
- **Returns (raw)**: `ApiResult[ImportPhoneNumberResponse, ImportPhoneNumberErrorBody]`
- **Error**: `ImportPhoneNumberErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberImportRequest` | `amazon_connect/models/phone_number_import_request.py` |
| `PhoneNumberImportRequestDict` | `amazon_connect/models/phone_number_import_request.py` |
| `ImportPhoneNumberResponse` | `amazon_connect/models/import_phone_number_response.py` |
| `ImportPhoneNumberErrorBody` | `amazon_connect/errors/import_phone_number_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.phone_number.list_phone_numbers_v2

- **Route**: `POST /phone-number/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_phone_numbers_v2(*, body: PhoneNumberListRequest | PhoneNumberListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPhoneNumbersV2Response`
- **Returns (raw)**: `ApiResult[ListPhoneNumbersV2Response, ListPhoneNumbersV2ErrorBody]`
- **Error**: `ListPhoneNumbersV2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberListRequest` | `amazon_connect/models/phone_number_list_request.py` |
| `PhoneNumberListRequestDict` | `amazon_connect/models/phone_number_list_request.py` |
| `ListPhoneNumbersV2Response` | `amazon_connect/models/list_phone_numbers_v2_response.py` |
| `ListPhoneNumbersV2ErrorBody` | `amazon_connect/errors/list_phone_numbers_v2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.phone_number.release_phone_number

- **Route**: `DELETE /phone-number/{PhoneNumberId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def release_phone_number(phone_number_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number_id`
- **Params**: `phone_number_id` — path `PhoneNumberId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ReleasePhoneNumberErrorBody]`
- **Error**: `ReleasePhoneNumberErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReleasePhoneNumberErrorBody` | `amazon_connect/errors/release_phone_number_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.phone_number.search_available_phone_numbers

- **Route**: `POST /phone-number/search-available`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_available_phone_numbers(*, body: PhoneNumberSearchAvailableRequest | PhoneNumberSearchAvailableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchAvailablePhoneNumbersResponse`
- **Returns (raw)**: `ApiResult[SearchAvailablePhoneNumbersResponse, SearchAvailablePhoneNumbersErrorBody]`
- **Error**: `SearchAvailablePhoneNumbersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberSearchAvailableRequest` | `amazon_connect/models/phone_number_search_available_request.py` |
| `PhoneNumberSearchAvailableRequestDict` | `amazon_connect/models/phone_number_search_available_request.py` |
| `SearchAvailablePhoneNumbersResponse` | `amazon_connect/models/search_available_phone_numbers_response.py` |
| `SearchAvailablePhoneNumbersErrorBody` | `amazon_connect/errors/search_available_phone_numbers_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.phone_number.update_phone_number

- **Route**: `PUT /phone-number/{PhoneNumberId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_phone_number(phone_number_id: str, *, body: PhoneNumberRequest | PhoneNumberRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number_id`
- **Params**: `phone_number_id` — path `PhoneNumberId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePhoneNumberResponse`
- **Returns (raw)**: `ApiResult[UpdatePhoneNumberResponse, UpdatePhoneNumberErrorBody]`
- **Error**: `UpdatePhoneNumberErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberRequest` | `amazon_connect/models/phone_number_request.py` |
| `PhoneNumberRequestDict` | `amazon_connect/models/phone_number_request.py` |
| `UpdatePhoneNumberResponse` | `amazon_connect/models/update_phone_number_response.py` |
| `UpdatePhoneNumberErrorBody` | `amazon_connect/errors/update_phone_number_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

