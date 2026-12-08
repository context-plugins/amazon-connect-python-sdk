<!-- Generated file — do not edit; regenerated with the SDK. -->

# Version — operations

Accessor: `client.version` · Source: `amazon_connect/apis/version.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.version.create_contact_flow_module_version

- **Route**: `PUT /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/version`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_flow_module_version(instance_id: str, contact_flow_module_id: str, *, body: ContactFlowModulesVersionRequest | ContactFlowModulesVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `body` — JSON body
- **Returns (parsed)**: `CreateContactFlowModuleVersionResponse`
- **Returns (raw)**: `ApiResult[CreateContactFlowModuleVersionResponse, CreateContactFlowModuleVersionErrorBody]`
- **Error**: `CreateContactFlowModuleVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowModulesVersionRequest` | `amazon_connect/models/contact_flow_modules_version_request.py` |
| `ContactFlowModulesVersionRequestDict` | `amazon_connect/models/contact_flow_modules_version_request.py` |
| `CreateContactFlowModuleVersionResponse` | `amazon_connect/models/create_contact_flow_module_version_response.py` |
| `CreateContactFlowModuleVersionErrorBody` | `amazon_connect/errors/create_contact_flow_module_version_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.create_contact_flow_version

- **Route**: `PUT /contact-flows/{InstanceId}/{ContactFlowId}/version`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_flow_version(instance_id: str, contact_flow_id: str, *, body: ContactFlowsVersionRequest | ContactFlowsVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `body` — JSON body
- **Returns (parsed)**: `CreateContactFlowVersionResponse`
- **Returns (raw)**: `ApiResult[CreateContactFlowVersionResponse, CreateContactFlowVersionErrorBody]`
- **Error**: `CreateContactFlowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsVersionRequest` | `amazon_connect/models/contact_flows_version_request.py` |
| `ContactFlowsVersionRequestDict` | `amazon_connect/models/contact_flows_version_request.py` |
| `CreateContactFlowVersionResponse` | `amazon_connect/models/create_contact_flow_version_response.py` |
| `CreateContactFlowVersionErrorBody` | `amazon_connect/errors/create_contact_flow_version_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.create_view_version

- **Route**: `PUT /views/{InstanceId}/{ViewId}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_view_version(instance_id: str, view_id: str, *, body: ViewsVersionsRequest | ViewsVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId` · `body` — JSON body
- **Returns (parsed)**: `CreateViewVersionResponse`
- **Returns (raw)**: `ApiResult[CreateViewVersionResponse, CreateViewVersionErrorBody]`
- **Error**: `CreateViewVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewsVersionsRequest` | `amazon_connect/models/views_versions_request.py` |
| `ViewsVersionsRequestDict` | `amazon_connect/models/views_versions_request.py` |
| `CreateViewVersionResponse` | `amazon_connect/models/create_view_version_response.py` |
| `CreateViewVersionErrorBody` | `amazon_connect/errors/create_view_version_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.delete_contact_flow_module_version

- **Route**: `DELETE /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/version/{ContactFlowModuleVersion}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_flow_module_version(instance_id: str, contact_flow_module_id: str, contact_flow_module_version: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`, `contact_flow_module_version`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `contact_flow_module_version` — path `ContactFlowModuleVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactFlowModuleVersionErrorBody]`
- **Error**: `DeleteContactFlowModuleVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactFlowModuleVersionErrorBody` | `amazon_connect/errors/delete_contact_flow_module_version_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.delete_contact_flow_version

- **Route**: `DELETE /contact-flows/{InstanceId}/{ContactFlowId}/version/{ContactFlowVersion}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_flow_version(instance_id: str, contact_flow_id: str, contact_flow_version: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`, `contact_flow_version`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `contact_flow_version` — path `ContactFlowVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactFlowVersionErrorBody]`
- **Error**: `DeleteContactFlowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactFlowVersionErrorBody` | `amazon_connect/errors/delete_contact_flow_version_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.delete_view_version

- **Route**: `DELETE /views/{InstanceId}/{ViewId}/versions/{ViewVersion}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_view_version(instance_id: str, view_id: str, view_version: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`, `view_version`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId` · `view_version` — path `ViewVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteViewVersionErrorBody]`
- **Error**: `DeleteViewVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteViewVersionErrorBody` | `amazon_connect/errors/delete_view_version_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.list_contact_flow_module_versions

- **Route**: `GET /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_flow_module_versions(instance_id: str, contact_flow_module_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListContactFlowModuleVersionsResponse`
- **Returns (raw)**: `ApiResult[ListContactFlowModuleVersionsResponse, ListContactFlowModuleVersionsErrorBody]`
- **Error**: `ListContactFlowModuleVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactFlowModuleVersionsResponse` | `amazon_connect/models/list_contact_flow_module_versions_response.py` |
| `ListContactFlowModuleVersionsErrorBody` | `amazon_connect/errors/list_contact_flow_module_versions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.list_contact_flow_versions

- **Route**: `GET /contact-flows/{InstanceId}/{ContactFlowId}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_flow_versions(instance_id: str, contact_flow_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListContactFlowVersionsResponse`
- **Returns (raw)**: `ApiResult[ListContactFlowVersionsResponse, ListContactFlowVersionsErrorBody]`
- **Error**: `ListContactFlowVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactFlowVersionsResponse` | `amazon_connect/models/list_contact_flow_versions_response.py` |
| `ListContactFlowVersionsErrorBody` | `amazon_connect/errors/list_contact_flow_versions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.list_evaluation_form_versions

- **Route**: `GET /evaluation-forms/{InstanceId}/{EvaluationFormId}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_evaluation_form_versions(instance_id: str, evaluation_form_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEvaluationFormVersionsResponse`
- **Returns (raw)**: `ApiResult[ListEvaluationFormVersionsResponse, ListEvaluationFormVersionsErrorBody]`
- **Error**: `ListEvaluationFormVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEvaluationFormVersionsResponse` | `amazon_connect/models/list_evaluation_form_versions_response.py` |
| `ListEvaluationFormVersionsErrorBody` | `amazon_connect/errors/list_evaluation_form_versions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.version.list_view_versions

- **Route**: `GET /views/{InstanceId}/{ViewId}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_view_versions(instance_id: str, view_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `view_id`
- **Params**: `instance_id` — path `InstanceId` · `view_id` — path `ViewId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListViewVersionsResponse`
- **Returns (raw)**: `ApiResult[ListViewVersionsResponse, ListViewVersionsErrorBody]`
- **Error**: `ListViewVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListViewVersionsResponse` | `amazon_connect/models/list_view_versions_response.py` |
| `ListViewVersionsErrorBody` | `amazon_connect/errors/list_view_versions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_connect/models/too_many_requests_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

