<!-- Generated file — do not edit; regenerated with the SDK. -->

# Prompts — operations

Accessor: `client.prompts` · Source: `amazon_connect/apis/prompts.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.prompts.create_prompt

- **Route**: `PUT /prompts/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_prompt(instance_id: str, *, body: PromptsRequest | PromptsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreatePromptResponse`
- **Returns (raw)**: `ApiResult[CreatePromptResponse, CreatePromptErrorBody]`
- **Error**: `CreatePromptErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptsRequest` | `amazon_connect/models/prompts_request.py` |
| `PromptsRequestDict` | `amazon_connect/models/prompts_request.py` |
| `CreatePromptResponse` | `amazon_connect/models/create_prompt_response.py` |
| `CreatePromptErrorBody` | `amazon_connect/errors/create_prompt_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.prompts.delete_prompt

- **Route**: `DELETE /prompts/{InstanceId}/{PromptId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_prompt(instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `prompt_id`
- **Params**: `instance_id` — path `InstanceId` · `prompt_id` — path `PromptId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePromptErrorBody]`
- **Error**: `DeletePromptErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePromptErrorBody` | `amazon_connect/errors/delete_prompt_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.prompts.describe_prompt

- **Route**: `GET /prompts/{InstanceId}/{PromptId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_prompt(instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `prompt_id`
- **Params**: `instance_id` — path `InstanceId` · `prompt_id` — path `PromptId`
- **Returns (parsed)**: `DescribePromptResponse`
- **Returns (raw)**: `ApiResult[DescribePromptResponse, DescribePromptErrorBody]`
- **Error**: `DescribePromptErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePromptResponse` | `amazon_connect/models/describe_prompt_response.py` |
| `DescribePromptErrorBody` | `amazon_connect/errors/describe_prompt_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.prompts.update_prompt

- **Route**: `POST /prompts/{InstanceId}/{PromptId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_prompt(instance_id: str, prompt_id: str, *, body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `prompt_id`
- **Params**: `instance_id` — path `InstanceId` · `prompt_id` — path `PromptId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePromptResponse`
- **Returns (raw)**: `ApiResult[UpdatePromptResponse, UpdatePromptErrorBody]`
- **Error**: `UpdatePromptErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptsRequestUpdatePrompt` | `amazon_connect/models/prompts_request_update_prompt.py` |
| `PromptsRequestUpdatePromptDict` | `amazon_connect/models/prompts_request_update_prompt.py` |
| `UpdatePromptResponse` | `amazon_connect/models/update_prompt_response.py` |
| `UpdatePromptErrorBody` | `amazon_connect/errors/update_prompt_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

