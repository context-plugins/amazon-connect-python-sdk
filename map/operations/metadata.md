<!-- Generated file — do not edit; regenerated with the SDK. -->

# Metadata — operations

Accessor: `client.metadata` · Source: `amazon_connect/apis/metadata.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata.update_contact_flow_metadata

- **Route**: `POST /contact-flows/{InstanceId}/{ContactFlowId}/metadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_metadata(instance_id: str, contact_flow_id: str, *, body: ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowMetadataErrorBody]`
- **Error**: `UpdateContactFlowMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsMetadataRequest` | `amazon_connect/models/contact_flows_metadata_request.py` |
| `ContactFlowsMetadataRequestDict` | `amazon_connect/models/contact_flows_metadata_request.py` |
| `UpdateContactFlowMetadataErrorBody` | `amazon_connect/errors/update_contact_flow_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metadata.update_contact_flow_module_metadata

- **Route**: `POST /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/metadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_module_metadata(instance_id: str, contact_flow_module_id: str, *, body: ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowModuleMetadataErrorBody]`
- **Error**: `UpdateContactFlowModuleMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowModulesMetadataRequest` | `amazon_connect/models/contact_flow_modules_metadata_request.py` |
| `ContactFlowModulesMetadataRequestDict` | `amazon_connect/models/contact_flow_modules_metadata_request.py` |
| `UpdateContactFlowModuleMetadataErrorBody` | `amazon_connect/errors/update_contact_flow_module_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metadata.update_metric_metadata

- **Route**: `POST /metrics/definitions/{InstanceId}/{MetricId}/metadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_metric_metadata(instance_id: str, metric_id: str, *, body: MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `metric_id`
- **Params**: `instance_id` — path `InstanceId` · `metric_id` — path `MetricId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMetricMetadataErrorBody]`
- **Error**: `UpdateMetricMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsDefinitionsMetadataRequest` | `amazon_connect/models/metrics_definitions_metadata_request.py` |
| `MetricsDefinitionsMetadataRequestDict` | `amazon_connect/models/metrics_definitions_metadata_request.py` |
| `UpdateMetricMetadataErrorBody` | `amazon_connect/errors/update_metric_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metadata.update_phone_number_metadata

- **Route**: `PUT /phone-number/{PhoneNumberId}/metadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_phone_number_metadata(phone_number_id: str, *, body: PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number_id`
- **Params**: `phone_number_id` — path `PhoneNumberId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdatePhoneNumberMetadataErrorBody]`
- **Error**: `UpdatePhoneNumberMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberMetadataRequest` | `amazon_connect/models/phone_number_metadata_request.py` |
| `PhoneNumberMetadataRequestDict` | `amazon_connect/models/phone_number_metadata_request.py` |
| `UpdatePhoneNumberMetadataErrorBody` | `amazon_connect/errors/update_phone_number_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metadata.update_view_metadata

- **Route**: `POST /views/{InstanceId}/{ViewId}/metadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_view_metadata(instance_id: str, view_id: str, *, body: ViewsMetadataRequest | ViewsMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateViewMetadataErrorBody]`
- **Error**: `UpdateViewMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewsMetadataRequest` | `amazon_connect/models/views_metadata_request.py` |
| `ViewsMetadataRequestDict` | `amazon_connect/models/views_metadata_request.py` |
| `UpdateViewMetadataErrorBody` | `amazon_connect/errors/update_view_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.metadata.update_workspace_metadata

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/metadata`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_workspace_metadata(instance_id: str, workspace_id: str, *, body: WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWorkspaceMetadataErrorBody]`
- **Error**: `UpdateWorkspaceMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesMetadataRequest` | `amazon_connect/models/workspaces_metadata_request.py` |
| `WorkspacesMetadataRequestDict` | `amazon_connect/models/workspaces_metadata_request.py` |
| `UpdateWorkspaceMetadataErrorBody` | `amazon_connect/errors/update_workspace_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

