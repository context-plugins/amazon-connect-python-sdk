<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContactFlowModules — operations

Accessor: `client.contact_flow_modules` · Source: `amazon_connect/apis/contact_flow_modules.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact_flow_modules.create_contact_flow_module

- **Route**: `PUT /contact-flow-modules/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_flow_module(instance_id: str, *, body: ContactFlowModulesRequest | ContactFlowModulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateContactFlowModuleResponse`
- **Returns (raw)**: `ApiResult[CreateContactFlowModuleResponse, CreateContactFlowModuleErrorBody]`
- **Error**: `CreateContactFlowModuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidContactFlowModuleException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowModulesRequest` | `amazon_connect/models/contact_flow_modules_request.py` |
| `ContactFlowModulesRequestDict` | `amazon_connect/models/contact_flow_modules_request.py` |
| `CreateContactFlowModuleResponse` | `amazon_connect/models/create_contact_flow_module_response.py` |
| `CreateContactFlowModuleErrorBody` | `amazon_connect/errors/create_contact_flow_module_error.py` |
| `InvalidContactFlowModuleException` | `amazon_connect/models/invalid_contact_flow_module_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flow_modules.delete_contact_flow_module

- **Route**: `DELETE /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_flow_module(instance_id: str, contact_flow_module_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactFlowModuleErrorBody]`
- **Error**: `DeleteContactFlowModuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactFlowModuleErrorBody` | `amazon_connect/errors/delete_contact_flow_module_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flow_modules.describe_contact_flow_module

- **Route**: `GET /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contact_flow_module(instance_id: str, contact_flow_module_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId`
- **Returns (parsed)**: `DescribeContactFlowModuleResponse`
- **Returns (raw)**: `ApiResult[DescribeContactFlowModuleResponse, DescribeContactFlowModuleErrorBody]`
- **Error**: `DescribeContactFlowModuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactFlowModuleResponse` | `amazon_connect/models/describe_contact_flow_module_response.py` |
| `DescribeContactFlowModuleErrorBody` | `amazon_connect/errors/describe_contact_flow_module_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

