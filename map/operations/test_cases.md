<!-- Generated file — do not edit; regenerated with the SDK. -->

# TestCases — operations

Accessor: `client.test_cases` · Source: `amazon_connect/apis/test_cases.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.test_cases.create_test_case

- **Route**: `PUT /test-cases/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_test_case(instance_id: str, *, x_amz_resource_id: str | None = None, x_amz_last_modified_time: RFC3339DateTime | None = None, x_amz_last_modified_region: str | None = None, body: TestCasesRequest | TestCasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `x_amz_resource_id` — header `x-amz-resource-id` · `x_amz_last_modified_time` — header `x-amz-last-modified-time` · `x_amz_last_modified_region` — header `x-amz-last-modified-region` · `body` — JSON body
- **Returns (parsed)**: `CreateTestCaseResponse`
- **Returns (raw)**: `ApiResult[CreateTestCaseResponse, CreateTestCaseErrorBody]`
- **Error**: `CreateTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestCasesRequest` | `amazon_connect/models/test_cases_request.py` |
| `TestCasesRequestDict` | `amazon_connect/models/test_cases_request.py` |
| `CreateTestCaseResponse` | `amazon_connect/models/create_test_case_response.py` |
| `CreateTestCaseErrorBody` | `amazon_connect/errors/create_test_case_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.test_cases.delete_test_case

- **Route**: `DELETE /test-cases/{InstanceId}/{TestCaseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_test_case(instance_id: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — path `TestCaseId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTestCaseErrorBody]`
- **Error**: `DeleteTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTestCaseErrorBody` | `amazon_connect/errors/delete_test_case_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.test_cases.describe_test_case

- **Route**: `GET /test-cases/{InstanceId}/{TestCaseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_test_case(instance_id: str, test_case_id: str, *, status: StatusDescribeTestCaseOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — path `TestCaseId` · `status` — query
- **Returns (parsed)**: `DescribeTestCaseResponse`
- **Returns (raw)**: `ApiResult[DescribeTestCaseResponse, DescribeTestCaseErrorBody]`
- **Error**: `DescribeTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusDescribeTestCaseOrStr` | `amazon_connect/models/enums/status_describe_test_case.py` |
| `DescribeTestCaseResponse` | `amazon_connect/models/describe_test_case_response.py` |
| `DescribeTestCaseErrorBody` | `amazon_connect/errors/describe_test_case_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.test_cases.update_test_case

- **Route**: `POST /test-cases/{InstanceId}/{TestCaseId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_test_case(instance_id: str, test_case_id: str, *, x_amz_last_modified_time: RFC3339DateTime | None = None, x_amz_last_modified_region: str | None = None, body: TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — path `TestCaseId` · `x_amz_last_modified_time` — header `x-amz-last-modified-time` · `x_amz_last_modified_region` — header `x-amz-last-modified-region` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateTestCaseErrorBody]`
- **Error**: `UpdateTestCaseErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestCasesRequestUpdateTestCase` | `amazon_connect/models/test_cases_request_update_test_case.py` |
| `TestCasesRequestUpdateTestCaseDict` | `amazon_connect/models/test_cases_request_update_test_case.py` |
| `UpdateTestCaseErrorBody` | `amazon_connect/errors/update_test_case_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

