<!-- Generated file — do not edit; regenerated with the SDK. -->

# Views — operations

Accessor: `client.views` · Source: `amazon_connect/apis/views.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.views.create_view

- **Route**: `PUT /views/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_view(instance_id: str, *, body: ViewsRequest | ViewsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateViewResponse`
- **Returns (raw)**: `ApiResult[CreateViewResponse, CreateViewErrorBody]`
- **Error**: `CreateViewErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewsRequest` | `amazon_connect/models/views_request.py` |
| `ViewsRequestDict` | `amazon_connect/models/views_request.py` |
| `CreateViewResponse` | `amazon_connect/models/create_view_response.py` |
| `CreateViewErrorBody` | `amazon_connect/errors/create_view_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.views.delete_view

- **Route**: `DELETE /views/{InstanceId}/{ViewId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_view(instance_id: str, view_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteViewErrorBody]`
- **Error**: `DeleteViewErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteViewErrorBody` | `amazon_connect/errors/delete_view_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.views.describe_view2

- **Route**: `GET /views/{InstanceId}/{ViewId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_view2(instance_id: str, view_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId`
- **Returns (parsed)**: `DescribeViewResponse`
- **Returns (raw)**: `ApiResult[DescribeViewResponse, DescribeView2ErrorBody]`
- **Error**: `DescribeView2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeViewResponse` | `amazon_connect/models/describe_view_response.py` |
| `DescribeView2ErrorBody` | `amazon_connect/errors/describe_view2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.views.list_views

- **Route**: `GET /views/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_views(instance_id: str, *, type_: TypeListViewsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `type_` — query `type` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListViewsResponse`
- **Returns (raw)**: `ApiResult[ListViewsResponse, ListViewsErrorBody]`
- **Error**: `ListViewsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListViewsOrStr` | `amazon_connect/models/enums/type_list_views.py` |
| `ListViewsResponse` | `amazon_connect/models/list_views_response.py` |
| `ListViewsErrorBody` | `amazon_connect/errors/list_views_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.views.update_view_content

- **Route**: `POST /views/{InstanceId}/{ViewId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_view_content(instance_id: str, view_id: str, *, body: ViewsRequestUpdateViewContent | ViewsRequestUpdateViewContentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId` · `body` — JSON body
- **Returns (parsed)**: `UpdateViewContentResponse`
- **Returns (raw)**: `ApiResult[UpdateViewContentResponse, UpdateViewContentErrorBody]`
- **Error**: `UpdateViewContentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewsRequestUpdateViewContent` | `amazon_connect/models/views_request_update_view_content.py` |
| `ViewsRequestUpdateViewContentDict` | `amazon_connect/models/views_request_update_view_content.py` |
| `UpdateViewContentResponse` | `amazon_connect/models/update_view_content_response.py` |
| `UpdateViewContentErrorBody` | `amazon_connect/errors/update_view_content_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

