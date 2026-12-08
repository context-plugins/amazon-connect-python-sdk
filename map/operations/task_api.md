<!-- Generated file — do not edit; regenerated with the SDK. -->

# TaskApi — operations

Accessor: `client.task_api` · Source: `amazon_connect/apis/task_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.task_api.create_task_template

- **Route**: `PUT /instance/{InstanceId}/task/template`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_task_template(instance_id: str, *, body: InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateTaskTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateTaskTemplateResponse, CreateTaskTemplateErrorBody]`
- **Error**: `CreateTaskTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceTaskTemplateRequest` | `amazon_connect/models/instance_task_template_request.py` |
| `InstanceTaskTemplateRequestDict` | `amazon_connect/models/instance_task_template_request.py` |
| `CreateTaskTemplateResponse` | `amazon_connect/models/create_task_template_response.py` |
| `CreateTaskTemplateErrorBody` | `amazon_connect/errors/create_task_template_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.task_api.delete_task_template

- **Route**: `DELETE /instance/{InstanceId}/task/template/{TaskTemplateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_task_template(instance_id: str, task_template_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `task_template_id`
- **Params**: `instance_id` — path `InstanceId` · `task_template_id` — path `TaskTemplateId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTaskTemplateErrorBody]`
- **Error**: `DeleteTaskTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTaskTemplateErrorBody` | `amazon_connect/errors/delete_task_template_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.task_api.get_task_template

- **Route**: `GET /instance/{InstanceId}/task/template/{TaskTemplateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_task_template(instance_id: str, task_template_id: str, *, snapshot_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `task_template_id`
- **Params**: `instance_id` — path `InstanceId` · `task_template_id` — path `TaskTemplateId` · `snapshot_version` — query `snapshotVersion`
- **Returns (parsed)**: `GetTaskTemplateResponse`
- **Returns (raw)**: `ApiResult[GetTaskTemplateResponse, GetTaskTemplateErrorBody]`
- **Error**: `GetTaskTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaskTemplateResponse` | `amazon_connect/models/get_task_template_response.py` |
| `GetTaskTemplateErrorBody` | `amazon_connect/errors/get_task_template_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.task_api.list_task_templates

- **Route**: `GET /instance/{InstanceId}/task/template`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_task_templates(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, status: StatusListTaskTemplatesOrStr | None = None, name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `status` — query · `name` — query
- **Returns (parsed)**: `ListTaskTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListTaskTemplatesResponse, ListTaskTemplatesErrorBody]`
- **Error**: `ListTaskTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListTaskTemplatesOrStr` | `amazon_connect/models/enums/status_list_task_templates.py` |
| `ListTaskTemplatesResponse` | `amazon_connect/models/list_task_templates_response.py` |
| `ListTaskTemplatesErrorBody` | `amazon_connect/errors/list_task_templates_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.task_api.update_task_template

- **Route**: `POST /instance/{InstanceId}/task/template/{TaskTemplateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_task_template(task_template_id: str, instance_id: str, *, body: InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_template_id`, `instance_id`
- **Params**: `task_template_id` — path `TaskTemplateId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `UpdateTaskTemplateResponse`
- **Returns (raw)**: `ApiResult[UpdateTaskTemplateResponse, UpdateTaskTemplateErrorBody]`
- **Error**: `UpdateTaskTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceTaskTemplateRequestUpdateTaskTemplate` | `amazon_connect/models/instance_task_template_request_update_task_template.py` |
| `InstanceTaskTemplateRequestUpdateTaskTemplateDict` | `amazon_connect/models/instance_task_template_request_update_task_template.py` |
| `UpdateTaskTemplateResponse` | `amazon_connect/models/update_task_template_response.py` |
| `UpdateTaskTemplateErrorBody` | `amazon_connect/errors/update_task_template_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

