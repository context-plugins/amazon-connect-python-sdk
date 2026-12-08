<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContactEvaluations — operations

Accessor: `client.contact_evaluations` · Source: `amazon_connect/apis/contact_evaluations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact_evaluations.delete_contact_evaluation

- **Route**: `DELETE /contact-evaluations/{InstanceId}/{EvaluationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_evaluation(instance_id: str, evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_id` — path `EvaluationId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteContactEvaluationErrorBody]`
- **Error**: `DeleteContactEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactEvaluationErrorBody` | `amazon_connect/errors/delete_contact_evaluation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_evaluations.describe_contact_evaluation

- **Route**: `GET /contact-evaluations/{InstanceId}/{EvaluationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contact_evaluation(instance_id: str, evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_id` — path `EvaluationId`
- **Returns (parsed)**: `DescribeContactEvaluationResponse`
- **Returns (raw)**: `ApiResult[DescribeContactEvaluationResponse, DescribeContactEvaluationErrorBody]`
- **Error**: `DescribeContactEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactEvaluationResponse` | `amazon_connect/models/describe_contact_evaluation_response.py` |
| `DescribeContactEvaluationErrorBody` | `amazon_connect/errors/describe_contact_evaluation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_evaluations.list_contact_evaluations

- **Route**: `GET /contact-evaluations/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_evaluations(instance_id: str, contact_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — query `contactId` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListContactEvaluationsResponse`
- **Returns (raw)**: `ApiResult[ListContactEvaluationsResponse, ListContactEvaluationsErrorBody]`
- **Error**: `ListContactEvaluationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactEvaluationsResponse` | `amazon_connect/models/list_contact_evaluations_response.py` |
| `ListContactEvaluationsErrorBody` | `amazon_connect/errors/list_contact_evaluations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_evaluations.start_contact_evaluation

- **Route**: `PUT /contact-evaluations/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_contact_evaluation(instance_id: str, *, body: ContactEvaluationsRequestStartContactEvaluation | ContactEvaluationsRequestStartContactEvaluationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `StartContactEvaluationResponse`
- **Returns (raw)**: `ApiResult[StartContactEvaluationResponse, StartContactEvaluationErrorBody]`
- **Error**: `StartContactEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactEvaluationsRequestStartContactEvaluation` | `amazon_connect/models/contact_evaluations_request_start_contact_evaluation.py` |
| `ContactEvaluationsRequestStartContactEvaluationDict` | `amazon_connect/models/contact_evaluations_request_start_contact_evaluation.py` |
| `StartContactEvaluationResponse` | `amazon_connect/models/start_contact_evaluation_response.py` |
| `StartContactEvaluationErrorBody` | `amazon_connect/errors/start_contact_evaluation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_evaluations.update_contact_evaluation

- **Route**: `POST /contact-evaluations/{InstanceId}/{EvaluationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_evaluation(instance_id: str, evaluation_id: str, *, body: ContactEvaluationsRequest | ContactEvaluationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_id` — path `EvaluationId` · `body` — JSON body
- **Returns (parsed)**: `UpdateContactEvaluationResponse`
- **Returns (raw)**: `ApiResult[UpdateContactEvaluationResponse, UpdateContactEvaluationErrorBody]`
- **Error**: `UpdateContactEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactEvaluationsRequest` | `amazon_connect/models/contact_evaluations_request.py` |
| `ContactEvaluationsRequestDict` | `amazon_connect/models/contact_evaluations_request.py` |
| `UpdateContactEvaluationResponse` | `amazon_connect/models/update_contact_evaluation_response.py` |
| `UpdateContactEvaluationErrorBody` | `amazon_connect/errors/update_contact_evaluation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

