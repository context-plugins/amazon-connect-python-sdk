<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContactFlows — operations

Accessor: `client.contact_flows` · Source: `amazon_connect/apis/contact_flows.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact_flows.associate_phone_number_contact_flow

- **Route**: `PUT /phone-number/{PhoneNumberId}/contact-flow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_phone_number_contact_flow(phone_number_id: str, *, body: PhoneNumberContactFlowRequest | PhoneNumberContactFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number_id`
- **Params**: `phone_number_id` — path `PhoneNumberId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociatePhoneNumberContactFlowErrorBody]`
- **Error**: `AssociatePhoneNumberContactFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberContactFlowRequest` | `amazon_connect/models/phone_number_contact_flow_request.py` |
| `PhoneNumberContactFlowRequestDict` | `amazon_connect/models/phone_number_contact_flow_request.py` |
| `AssociatePhoneNumberContactFlowErrorBody` | `amazon_connect/errors/associate_phone_number_contact_flow_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flows.create_contact_flow

- **Route**: `PUT /contact-flows/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_flow(instance_id: str, *, body: ContactFlowsRequest | ContactFlowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateContactFlowResponse`
- **Returns (raw)**: `ApiResult[CreateContactFlowResponse, CreateContactFlowErrorBody]`
- **Error**: `CreateContactFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidContactFlowException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsRequest` | `amazon_connect/models/contact_flows_request.py` |
| `ContactFlowsRequestDict` | `amazon_connect/models/contact_flows_request.py` |
| `CreateContactFlowResponse` | `amazon_connect/models/create_contact_flow_response.py` |
| `CreateContactFlowErrorBody` | `amazon_connect/errors/create_contact_flow_error.py` |
| `InvalidContactFlowException` | `amazon_connect/models/invalid_contact_flow_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flows.delete_contact_flow

- **Route**: `DELETE /contact-flows/{InstanceId}/{ContactFlowId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_flow(instance_id: str, contact_flow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactFlowErrorBody]`
- **Error**: `DeleteContactFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactFlowErrorBody` | `amazon_connect/errors/delete_contact_flow_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flows.describe_contact_flow

- **Route**: `GET /contact-flows/{InstanceId}/{ContactFlowId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contact_flow(instance_id: str, contact_flow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId`
- **Returns (parsed)**: `DescribeContactFlowResponse`
- **Returns (raw)**: `ApiResult[DescribeContactFlowResponse, DescribeContactFlowErrorBody]`
- **Error**: `DescribeContactFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ContactFlowNotPublishedException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactFlowResponse` | `amazon_connect/models/describe_contact_flow_response.py` |
| `DescribeContactFlowErrorBody` | `amazon_connect/errors/describe_contact_flow_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ContactFlowNotPublishedException` | `amazon_connect/models/contact_flow_not_published_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flows.disassociate_phone_number_contact_flow

- **Route**: `DELETE /phone-number/{PhoneNumberId}/contact-flow`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_phone_number_contact_flow(phone_number_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `phone_number_id`, `instance_id`
- **Params**: `phone_number_id` — path `PhoneNumberId` · `instance_id` — query `instanceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociatePhoneNumberContactFlowErrorBody]`
- **Error**: `DisassociatePhoneNumberContactFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociatePhoneNumberContactFlowErrorBody` | `amazon_connect/errors/disassociate_phone_number_contact_flow_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contact_flows.list_contact_flows

- **Route**: `GET /contact-flows-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_flows(instance_id: str, *, contact_flow_types: list[ContactFlowTypeListContactFlowsOrStr] | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_types` — query `contactFlowTypes` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListContactFlowsResponse`
- **Returns (raw)**: `ApiResult[ListContactFlowsResponse, ListContactFlowsErrorBody]`
- **Error**: `ListContactFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowTypeListContactFlowsOrStr` | `amazon_connect/models/enums/contact_flow_type_list_contact_flows.py` |
| `ListContactFlowsResponse` | `amazon_connect/models/list_contact_flows_response.py` |
| `ListContactFlowsErrorBody` | `amazon_connect/errors/list_contact_flows_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

