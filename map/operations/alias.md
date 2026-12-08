<!-- Generated file — do not edit; regenerated with the SDK. -->

# Alias — operations

Accessor: `client.alias` · Source: `amazon_connect/apis/alias.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.alias.create_contact_flow_alias

- **Route**: `PUT /contact-flows/{InstanceId}/{ContactFlowId}/alias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_flow_alias(instance_id: str, contact_flow_id: str, *, body: ContactFlowsAliasRequest | ContactFlowsAliasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `body` — JSON body
- **Returns (parsed)**: `CreateContactFlowAliasResponse`
- **Returns (raw)**: `ApiResult[CreateContactFlowAliasResponse, CreateContactFlowAliasErrorBody]`
- **Error**: `CreateContactFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsAliasRequest` | `amazon_connect/models/contact_flows_alias_request.py` |
| `ContactFlowsAliasRequestDict` | `amazon_connect/models/contact_flows_alias_request.py` |
| `CreateContactFlowAliasResponse` | `amazon_connect/models/create_contact_flow_alias_response.py` |
| `CreateContactFlowAliasErrorBody` | `amazon_connect/errors/create_contact_flow_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.create_contact_flow_module_alias

- **Route**: `PUT /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_flow_module_alias(instance_id: str, contact_flow_module_id: str, *, body: ContactFlowModulesAliasRequest | ContactFlowModulesAliasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `body` — JSON body
- **Returns (parsed)**: `CreateContactFlowModuleAliasResponse`
- **Returns (raw)**: `ApiResult[CreateContactFlowModuleAliasResponse, CreateContactFlowModuleAliasErrorBody]`
- **Error**: `CreateContactFlowModuleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowModulesAliasRequest` | `amazon_connect/models/contact_flow_modules_alias_request.py` |
| `ContactFlowModulesAliasRequestDict` | `amazon_connect/models/contact_flow_modules_alias_request.py` |
| `CreateContactFlowModuleAliasResponse` | `amazon_connect/models/create_contact_flow_module_alias_response.py` |
| `CreateContactFlowModuleAliasErrorBody` | `amazon_connect/errors/create_contact_flow_module_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.delete_contact_flow_alias

- **Route**: `DELETE /contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_flow_alias(instance_id: str, contact_flow_id: str, alias_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`, `alias_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `alias_id` — path `AliasId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactFlowAliasErrorBody]`
- **Error**: `DeleteContactFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactFlowAliasErrorBody` | `amazon_connect/errors/delete_contact_flow_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.delete_contact_flow_module_alias

- **Route**: `DELETE /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_flow_module_alias(instance_id: str, contact_flow_module_id: str, alias_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`, `alias_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `alias_id` — path `AliasId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactFlowModuleAliasErrorBody]`
- **Error**: `DeleteContactFlowModuleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactFlowModuleAliasErrorBody` | `amazon_connect/errors/delete_contact_flow_module_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.describe_contact_flow_alias

- **Route**: `GET /contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contact_flow_alias(instance_id: str, contact_flow_id: str, alias_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`, `alias_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `alias_id` — path `AliasId`
- **Returns (parsed)**: `DescribeContactFlowAliasResponse`
- **Returns (raw)**: `ApiResult[DescribeContactFlowAliasResponse, DescribeContactFlowAliasErrorBody]`
- **Error**: `DescribeContactFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactFlowAliasResponse` | `amazon_connect/models/describe_contact_flow_alias_response.py` |
| `DescribeContactFlowAliasErrorBody` | `amazon_connect/errors/describe_contact_flow_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.describe_contact_flow_module_alias

- **Route**: `GET /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contact_flow_module_alias(instance_id: str, contact_flow_module_id: str, alias_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`, `alias_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `alias_id` — path `AliasId`
- **Returns (parsed)**: `DescribeContactFlowModuleAliasResponse`
- **Returns (raw)**: `ApiResult[DescribeContactFlowModuleAliasResponse, DescribeContactFlowModuleAliasErrorBody]`
- **Error**: `DescribeContactFlowModuleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactFlowModuleAliasResponse` | `amazon_connect/models/describe_contact_flow_module_alias_response.py` |
| `DescribeContactFlowModuleAliasErrorBody` | `amazon_connect/errors/describe_contact_flow_module_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.update_contact_flow_alias

- **Route**: `POST /contact-flows/{InstanceId}/{ContactFlowId}/alias/{AliasId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_alias(instance_id: str, contact_flow_id: str, alias_id: str, *, body: ContactFlowsAliasAliasIdRequest | ContactFlowsAliasAliasIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`, `alias_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `alias_id` — path `AliasId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowAliasErrorBody]`
- **Error**: `UpdateContactFlowAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsAliasAliasIdRequest` | `amazon_connect/models/contact_flows_alias_alias_id_request.py` |
| `ContactFlowsAliasAliasIdRequestDict` | `amazon_connect/models/contact_flows_alias_alias_id_request.py` |
| `UpdateContactFlowAliasErrorBody` | `amazon_connect/errors/update_contact_flow_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.alias.update_contact_flow_module_alias

- **Route**: `POST /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/alias/{AliasId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_module_alias(instance_id: str, contact_flow_module_id: str, alias_id: str, *, body: ContactFlowModulesAliasAliasIdRequest | ContactFlowModulesAliasAliasIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`, `alias_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `alias_id` — path `AliasId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowModuleAliasErrorBody]`
- **Error**: `UpdateContactFlowModuleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowModulesAliasAliasIdRequest` | `amazon_connect/models/contact_flow_modules_alias_alias_id_request.py` |
| `ContactFlowModulesAliasAliasIdRequestDict` | `amazon_connect/models/contact_flow_modules_alias_alias_id_request.py` |
| `UpdateContactFlowModuleAliasErrorBody` | `amazon_connect/errors/update_contact_flow_module_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

