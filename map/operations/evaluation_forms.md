<!-- Generated file — do not edit; regenerated with the SDK. -->

# EvaluationForms — operations

Accessor: `client.evaluation_forms` · Source: `amazon_connect/apis/evaluation_forms.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.evaluation_forms.create_evaluation_form

- **Route**: `PUT /evaluation-forms/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_evaluation_form(instance_id: str, *, body: EvaluationFormsRequest | EvaluationFormsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateEvaluationFormResponse`
- **Returns (raw)**: `ApiResult[CreateEvaluationFormResponse, CreateEvaluationFormErrorBody]`
- **Error**: `CreateEvaluationFormErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationFormsRequest` | `amazon_connect/models/evaluation_forms_request.py` |
| `EvaluationFormsRequestDict` | `amazon_connect/models/evaluation_forms_request.py` |
| `CreateEvaluationFormResponse` | `amazon_connect/models/create_evaluation_form_response.py` |
| `CreateEvaluationFormErrorBody` | `amazon_connect/errors/create_evaluation_form_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.evaluation_forms.delete_evaluation_form

- **Route**: `DELETE /evaluation-forms/{InstanceId}/{EvaluationFormId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_evaluation_form(instance_id: str, evaluation_form_id: str, *, version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `version` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteEvaluationFormErrorBody]`
- **Error**: `DeleteEvaluationFormErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEvaluationFormErrorBody` | `amazon_connect/errors/delete_evaluation_form_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.evaluation_forms.describe_evaluation_form

- **Route**: `GET /evaluation-forms/{InstanceId}/{EvaluationFormId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_evaluation_form(instance_id: str, evaluation_form_id: str, *, version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `version` — query
- **Returns (parsed)**: `DescribeEvaluationFormResponse`
- **Returns (raw)**: `ApiResult[DescribeEvaluationFormResponse, DescribeEvaluationFormErrorBody]`
- **Error**: `DescribeEvaluationFormErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEvaluationFormResponse` | `amazon_connect/models/describe_evaluation_form_response.py` |
| `DescribeEvaluationFormErrorBody` | `amazon_connect/errors/describe_evaluation_form_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.evaluation_forms.list_evaluation_forms

- **Route**: `GET /evaluation-forms/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_evaluation_forms(instance_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEvaluationFormsResponse`
- **Returns (raw)**: `ApiResult[ListEvaluationFormsResponse, ListEvaluationFormsErrorBody]`
- **Error**: `ListEvaluationFormsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEvaluationFormsResponse` | `amazon_connect/models/list_evaluation_forms_response.py` |
| `ListEvaluationFormsErrorBody` | `amazon_connect/errors/list_evaluation_forms_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.evaluation_forms.update_evaluation_form

- **Route**: `PUT /evaluation-forms/{InstanceId}/{EvaluationFormId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_evaluation_form(instance_id: str, evaluation_form_id: str, *, body: EvaluationFormsRequestUpdateEvaluationForm | EvaluationFormsRequestUpdateEvaluationFormDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `body` — JSON body
- **Returns (parsed)**: `UpdateEvaluationFormResponse`
- **Returns (raw)**: `ApiResult[UpdateEvaluationFormResponse, UpdateEvaluationFormErrorBody]`
- **Error**: `UpdateEvaluationFormErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationFormsRequestUpdateEvaluationForm` | `amazon_connect/models/evaluation_forms_request_update_evaluation_form.py` |
| `EvaluationFormsRequestUpdateEvaluationFormDict` | `amazon_connect/models/evaluation_forms_request_update_evaluation_form.py` |
| `UpdateEvaluationFormResponse` | `amazon_connect/models/update_evaluation_form_response.py` |
| `UpdateEvaluationFormErrorBody` | `amazon_connect/errors/update_evaluation_form_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

