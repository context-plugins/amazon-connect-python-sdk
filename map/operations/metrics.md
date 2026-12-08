<!-- Generated file — do not edit; regenerated with the SDK. -->

# Metrics — operations

Accessor: `client.metrics` · Source: `amazon_connect/apis/metrics.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metrics.create_metric

- **Route**: `PUT /metrics/definitions/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_metric(instance_id: str, *, body: MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateMetricResponse`
- **Returns (raw)**: `ApiResult[CreateMetricResponse, CreateMetricErrorBody]`
- **Error**: `CreateMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsDefinitionsRequest` | `amazon_connect/models/metrics_definitions_request.py` |
| `MetricsDefinitionsRequestDict` | `amazon_connect/models/metrics_definitions_request.py` |
| `CreateMetricResponse` | `amazon_connect/models/create_metric_response.py` |
| `CreateMetricErrorBody` | `amazon_connect/errors/create_metric_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.delete_metric

- **Route**: `DELETE /metrics/definitions/{InstanceId}/{MetricId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_metric(instance_id: str, metric_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `metric_id`
- **Params**: `instance_id` — path `InstanceId` · `metric_id` — path `MetricId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMetricErrorBody]`
- **Error**: `DeleteMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMetricErrorBody` | `amazon_connect/errors/delete_metric_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.describe_metric

- **Route**: `GET /metrics/definitions/{InstanceId}/{MetricId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_metric(instance_id: str, metric_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `metric_id`
- **Params**: `instance_id` — path `InstanceId` · `metric_id` — path `MetricId`
- **Returns (parsed)**: `DescribeMetricResponse`
- **Returns (raw)**: `ApiResult[DescribeMetricResponse, DescribeMetricErrorBody]`
- **Error**: `DescribeMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMetricResponse` | `amazon_connect/models/describe_metric_response.py` |
| `DescribeMetricErrorBody` | `amazon_connect/errors/describe_metric_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.get_contact_metrics

- **Route**: `POST /metrics/contact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_contact_metrics(*, body: MetricsContactRequest | MetricsContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetContactMetricsResponse`
- **Returns (raw)**: `ApiResult[GetContactMetricsResponse, GetContactMetricsErrorBody]`
- **Error**: `GetContactMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsContactRequest` | `amazon_connect/models/metrics_contact_request.py` |
| `MetricsContactRequestDict` | `amazon_connect/models/metrics_contact_request.py` |
| `GetContactMetricsResponse` | `amazon_connect/models/get_contact_metrics_response.py` |
| `GetContactMetricsErrorBody` | `amazon_connect/errors/get_contact_metrics_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.get_current_metric_data

- **Route**: `POST /metrics/current/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_current_metric_data(instance_id: str, *, body: MetricsCurrentRequest | MetricsCurrentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `GetCurrentMetricDataResponse`
- **Returns (raw)**: `ApiResult[GetCurrentMetricDataResponse, GetCurrentMetricDataErrorBody]`
- **Error**: `GetCurrentMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsCurrentRequest` | `amazon_connect/models/metrics_current_request.py` |
| `MetricsCurrentRequestDict` | `amazon_connect/models/metrics_current_request.py` |
| `GetCurrentMetricDataResponse` | `amazon_connect/models/get_current_metric_data_response.py` |
| `GetCurrentMetricDataErrorBody` | `amazon_connect/errors/get_current_metric_data_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.get_current_user_data

- **Route**: `POST /metrics/userdata/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_current_user_data(instance_id: str, *, body: MetricsUserdataRequest | MetricsUserdataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `GetCurrentUserDataResponse`
- **Returns (raw)**: `ApiResult[GetCurrentUserDataResponse, GetCurrentUserDataErrorBody]`
- **Error**: `GetCurrentUserDataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsUserdataRequest` | `amazon_connect/models/metrics_userdata_request.py` |
| `MetricsUserdataRequestDict` | `amazon_connect/models/metrics_userdata_request.py` |
| `GetCurrentUserDataResponse` | `amazon_connect/models/get_current_user_data_response.py` |
| `GetCurrentUserDataErrorBody` | `amazon_connect/errors/get_current_user_data_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.get_metric_data

- **Route**: `POST /metrics/historical/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_metric_data(instance_id: str, *, body: MetricsHistoricalRequest | MetricsHistoricalRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `GetMetricDataResponse`
- **Returns (raw)**: `ApiResult[GetMetricDataResponse, GetMetricDataErrorBody]`
- **Error**: `GetMetricDataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsHistoricalRequest` | `amazon_connect/models/metrics_historical_request.py` |
| `MetricsHistoricalRequestDict` | `amazon_connect/models/metrics_historical_request.py` |
| `GetMetricDataResponse` | `amazon_connect/models/get_metric_data_response.py` |
| `GetMetricDataErrorBody` | `amazon_connect/errors/get_metric_data_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.get_metric_data_v2

- **Route**: `POST /metrics/data`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_metric_data_v2(*, body: MetricsDataRequest | MetricsDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMetricDataV2Response`
- **Returns (raw)**: `ApiResult[GetMetricDataV2Response, GetMetricDataV2ErrorBody]`
- **Error**: `GetMetricDataV2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsDataRequest` | `amazon_connect/models/metrics_data_request.py` |
| `MetricsDataRequestDict` | `amazon_connect/models/metrics_data_request.py` |
| `GetMetricDataV2Response` | `amazon_connect/models/get_metric_data_v2_response.py` |
| `GetMetricDataV2ErrorBody` | `amazon_connect/errors/get_metric_data_v2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metrics.list_metrics

- **Route**: `GET /metrics/definitions/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_metrics(instance_id: str, *, type_: TypeListMetricsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `type_` — query `type` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListMetricsResponse`
- **Returns (raw)**: `ApiResult[ListMetricsResponse, ListMetricsErrorBody]`
- **Error**: `ListMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListMetricsOrStr` | `amazon_connect/models/enums/type_list_metrics.py` |
| `ListMetricsResponse` | `amazon_connect/models/list_metrics_response.py` |
| `ListMetricsErrorBody` | `amazon_connect/errors/list_metrics_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

