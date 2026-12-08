<!-- Generated file — do not edit; regenerated with the SDK. -->

# PredefinedAttributes — operations

Accessor: `client.predefined_attributes` · Source: `amazon_connect/apis/predefined_attributes.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.predefined_attributes.create_predefined_attribute

- **Route**: `PUT /predefined-attributes/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_predefined_attribute(instance_id: str, *, body: PredefinedAttributesRequest | PredefinedAttributesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CreatePredefinedAttributeErrorBody]`
- **Error**: `CreatePredefinedAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PredefinedAttributesRequest` | `amazon_connect/models/predefined_attributes_request.py` |
| `PredefinedAttributesRequestDict` | `amazon_connect/models/predefined_attributes_request.py` |
| `CreatePredefinedAttributeErrorBody` | `amazon_connect/errors/create_predefined_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.predefined_attributes.delete_predefined_attribute

- **Route**: `DELETE /predefined-attributes/{InstanceId}/{Name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_predefined_attribute(instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `name`
- **Params**: `instance_id` — path `InstanceId` · `name` — path `Name`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePredefinedAttributeErrorBody]`
- **Error**: `DeletePredefinedAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceInUseException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePredefinedAttributeErrorBody` | `amazon_connect/errors/delete_predefined_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseException` | `amazon_connect/models/resource_in_use_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.predefined_attributes.describe_predefined_attribute

- **Route**: `GET /predefined-attributes/{InstanceId}/{Name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_predefined_attribute(instance_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `name`
- **Params**: `instance_id` — path `InstanceId` · `name` — path `Name`
- **Returns (parsed)**: `DescribePredefinedAttributeResponse`
- **Returns (raw)**: `ApiResult[DescribePredefinedAttributeResponse, DescribePredefinedAttributeErrorBody]`
- **Error**: `DescribePredefinedAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePredefinedAttributeResponse` | `amazon_connect/models/describe_predefined_attribute_response.py` |
| `DescribePredefinedAttributeErrorBody` | `amazon_connect/errors/describe_predefined_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.predefined_attributes.list_predefined_attributes

- **Route**: `GET /predefined-attributes/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_predefined_attributes(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPredefinedAttributesResponse`
- **Returns (raw)**: `ApiResult[ListPredefinedAttributesResponse, ListPredefinedAttributesErrorBody]`
- **Error**: `ListPredefinedAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPredefinedAttributesResponse` | `amazon_connect/models/list_predefined_attributes_response.py` |
| `ListPredefinedAttributesErrorBody` | `amazon_connect/errors/list_predefined_attributes_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.predefined_attributes.update_predefined_attribute

- **Route**: `POST /predefined-attributes/{InstanceId}/{Name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_predefined_attribute(instance_id: str, name: str, *, body: PredefinedAttributesRequestUpdatePredefinedAttribute | PredefinedAttributesRequestUpdatePredefinedAttributeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `name`
- **Params**: `instance_id` — path `InstanceId` · `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdatePredefinedAttributeErrorBody]`
- **Error**: `UpdatePredefinedAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PredefinedAttributesRequestUpdatePredefinedAttribute` | `amazon_connect/models/predefined_attributes_request_update_predefined_attribute.py` |
| `PredefinedAttributesRequestUpdatePredefinedAttributeDict` | `amazon_connect/models/predefined_attributes_request_update_predefined_attribute.py` |
| `UpdatePredefinedAttributeErrorBody` | `amazon_connect/errors/update_predefined_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

