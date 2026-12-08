<!-- Generated file — do not edit; regenerated with the SDK. -->

# Content — operations

Accessor: `client.content` · Source: `amazon_connect/apis/content.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.content.update_contact_flow_content

- **Route**: `POST /contact-flows/{InstanceId}/{ContactFlowId}/content`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_content(instance_id: str, contact_flow_id: str, *, body: ContactFlowsContentRequest | ContactFlowsContentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowContentErrorBody]`
- **Error**: `UpdateContactFlowContentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidContactFlowException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsContentRequest` | `amazon_connect/models/contact_flows_content_request.py` |
| `ContactFlowsContentRequestDict` | `amazon_connect/models/contact_flows_content_request.py` |
| `UpdateContactFlowContentErrorBody` | `amazon_connect/errors/update_contact_flow_content_error.py` |
| `InvalidContactFlowException` | `amazon_connect/models/invalid_contact_flow_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.content.update_contact_flow_module_content

- **Route**: `POST /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/content`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_module_content(instance_id: str, contact_flow_module_id: str, *, body: ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowModuleContentErrorBody]`
- **Error**: `UpdateContactFlowModuleContentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidContactFlowModuleException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowModulesContentRequest` | `amazon_connect/models/contact_flow_modules_content_request.py` |
| `ContactFlowModulesContentRequestDict` | `amazon_connect/models/contact_flow_modules_content_request.py` |
| `UpdateContactFlowModuleContentErrorBody` | `amazon_connect/errors/update_contact_flow_module_content_error.py` |
| `InvalidContactFlowModuleException` | `amazon_connect/models/invalid_contact_flow_module_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.content.update_metric_content

- **Route**: `POST /metrics/definitions/{InstanceId}/{MetricId}/content`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_metric_content(instance_id: str, metric_id: str, *, body: MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `metric_id`
- **Params**: `instance_id` — path `InstanceId` · `metric_id` — path `MetricId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMetricContentErrorBody]`
- **Error**: `UpdateMetricContentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsDefinitionsContentRequest` | `amazon_connect/models/metrics_definitions_content_request.py` |
| `MetricsDefinitionsContentRequestDict` | `amazon_connect/models/metrics_definitions_content_request.py` |
| `UpdateMetricContentErrorBody` | `amazon_connect/errors/update_metric_content_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

