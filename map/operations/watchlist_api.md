<!-- Generated file — do not edit; regenerated with the SDK. -->

# WatchlistApi — operations

Accessor: `client.watchlist_api` · Source: `amazon_connect/apis/watchlist_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.watchlist_api.create_watchlist

- **Route**: `POST /#CreateWatchlist`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def create_watchlist(x_amz_target: XAmzTargetAmazonConnectServiceWatchlistApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateWatchlistErrorBody]`
- **Error**: `CreateWatchlistErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceWatchlistApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_watchlist_api.py` |
| `CreateWatchlistErrorBody` | `amazon_connect/errors/create_watchlist_error.py` |

### client.watchlist_api.delete_watchlist

- **Route**: `POST /#DeleteWatchlist`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def delete_watchlist(x_amz_target: XAmzTargetDeleteWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWatchlistErrorBody]`
- **Error**: `DeleteWatchlistErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteWatchlistOrStr` | `amazon_connect/models/enums/x_amz_target_delete_watchlist.py` |
| `DeleteWatchlistErrorBody` | `amazon_connect/errors/delete_watchlist_error.py` |

### client.watchlist_api.describe_watchlist

- **Route**: `POST /#DescribeWatchlist`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_watchlist(x_amz_target: XAmzTargetDescribeWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeWatchlistErrorBody]`
- **Error**: `DescribeWatchlistErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeWatchlistOrStr` | `amazon_connect/models/enums/x_amz_target_describe_watchlist.py` |
| `DescribeWatchlistErrorBody` | `amazon_connect/errors/describe_watchlist_error.py` |

### client.watchlist_api.list_watchlists

- **Route**: `POST /#ListWatchlists`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_watchlists(x_amz_target: XAmzTargetListWatchlistsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWatchlistsErrorBody]`
- **Error**: `ListWatchlistsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWatchlistsOrStr` | `amazon_connect/models/enums/x_amz_target_list_watchlists.py` |
| `ListWatchlistsErrorBody` | `amazon_connect/errors/list_watchlists_error.py` |

### client.watchlist_api.update_watchlist

- **Route**: `POST /#UpdateWatchlist`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def update_watchlist(x_amz_target: XAmzTargetUpdateWatchlistOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateWatchlistErrorBody]`
- **Error**: `UpdateWatchlistErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateWatchlistOrStr` | `amazon_connect/models/enums/x_amz_target_update_watchlist.py` |
| `UpdateWatchlistErrorBody` | `amazon_connect/errors/update_watchlist_error.py` |

