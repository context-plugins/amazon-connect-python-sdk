<!-- Generated file — do not edit; regenerated with the SDK. -->

# Authentication — operations

Accessor: `client.authentication` · Source: `amazon_connect/apis/authentication.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authentication.get_federation_token

- **Route**: `GET /user/federate/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_federation_token(instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId`
- **Returns (parsed)**: `GetFederationTokenResponse`
- **Returns (raw)**: `ApiResult[GetFederationTokenResponse, GetFederationTokenErrorBody]`
- **Error**: `GetFederationTokenErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFederationTokenResponse` | `amazon_connect/models/get_federation_token_response.py` |
| `GetFederationTokenErrorBody` | `amazon_connect/errors/get_federation_token_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

