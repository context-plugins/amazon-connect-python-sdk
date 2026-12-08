<!-- Generated file — do not edit; regenerated with the SDK. -->

# FraudsterApi — operations

Accessor: `client.fraudster_api` · Source: `amazon_connect/apis/fraudster_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fraudster_api.associate_fraudster

- **Route**: `POST /#AssociateFraudster`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def associate_fraudster(x_amz_target: XAmzTargetAmazonConnectServiceFraudsterApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateFraudsterErrorBody]`
- **Error**: `AssociateFraudsterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceFraudsterApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_fraudster_api.py` |
| `AssociateFraudsterErrorBody` | `amazon_connect/errors/associate_fraudster_error.py` |

### client.fraudster_api.delete_fraudster

- **Route**: `POST /#DeleteFraudster`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_fraudster(x_amz_target: XAmzTargetDeleteFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFraudsterErrorBody]`
- **Error**: `DeleteFraudsterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFraudsterOrStr` | `amazon_connect/models/enums/x_amz_target_delete_fraudster.py` |
| `DeleteFraudsterErrorBody` | `amazon_connect/errors/delete_fraudster_error.py` |

### client.fraudster_api.describe_fraudster

- **Route**: `POST /#DescribeFraudster`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_fraudster(x_amz_target: XAmzTargetDescribeFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFraudsterErrorBody]`
- **Error**: `DescribeFraudsterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFraudsterOrStr` | `amazon_connect/models/enums/x_amz_target_describe_fraudster.py` |
| `DescribeFraudsterErrorBody` | `amazon_connect/errors/describe_fraudster_error.py` |

### client.fraudster_api.disassociate_fraudster

- **Route**: `POST /#DisassociateFraudster`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def disassociate_fraudster(x_amz_target: XAmzTargetDisassociateFraudsterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateFraudsterErrorBody]`
- **Error**: `DisassociateFraudsterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateFraudsterOrStr` | `amazon_connect/models/enums/x_amz_target_disassociate_fraudster.py` |
| `DisassociateFraudsterErrorBody` | `amazon_connect/errors/disassociate_fraudster_error.py` |

### client.fraudster_api.list_fraudsters

- **Route**: `POST /#ListFraudsters`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_fraudsters(x_amz_target: XAmzTargetListFraudstersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFraudstersErrorBody]`
- **Error**: `ListFraudstersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFraudstersOrStr` | `amazon_connect/models/enums/x_amz_target_list_fraudsters.py` |
| `ListFraudstersErrorBody` | `amazon_connect/errors/list_fraudsters_error.py` |

