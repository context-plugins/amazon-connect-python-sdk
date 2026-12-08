<!-- Generated file — do not edit; regenerated with the SDK. -->

# Attributes — operations

Accessor: `client.attributes` · Source: `amazon_connect/apis/attributes.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.attributes.create_data_table_attribute

- **Route**: `PUT /data-tables/{InstanceId}/{DataTableId}/attributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_data_table_attribute(instance_id: str, data_table_id: str, *, body: DataTablesAttributesRequest | DataTablesAttributesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `CreateDataTableAttributeResponse`
- **Returns (raw)**: `ApiResult[CreateDataTableAttributeResponse, CreateDataTableAttributeErrorBody]`
- **Error**: `CreateDataTableAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesAttributesRequest` | `amazon_connect/models/data_tables_attributes_request.py` |
| `DataTablesAttributesRequestDict` | `amazon_connect/models/data_tables_attributes_request.py` |
| `CreateDataTableAttributeResponse` | `amazon_connect/models/create_data_table_attribute_response.py` |
| `CreateDataTableAttributeErrorBody` | `amazon_connect/errors/create_data_table_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.delete_data_table_attribute

- **Route**: `DELETE /data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_data_table_attribute(instance_id: str, data_table_id: str, attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`, `attribute_name`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `attribute_name` — path `AttributeName`
- **Returns (parsed)**: `DeleteDataTableAttributeResponse`
- **Returns (raw)**: `ApiResult[DeleteDataTableAttributeResponse, DeleteDataTableAttributeErrorBody]`
- **Error**: `DeleteDataTableAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataTableAttributeResponse` | `amazon_connect/models/delete_data_table_attribute_response.py` |
| `DeleteDataTableAttributeErrorBody` | `amazon_connect/errors/delete_data_table_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.describe_data_table_attribute

- **Route**: `GET /data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_data_table_attribute(instance_id: str, data_table_id: str, attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`, `attribute_name`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `attribute_name` — path `AttributeName`
- **Returns (parsed)**: `DescribeDataTableAttributeResponse`
- **Returns (raw)**: `ApiResult[DescribeDataTableAttributeResponse, DescribeDataTableAttributeErrorBody]`
- **Error**: `DescribeDataTableAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDataTableAttributeResponse` | `amazon_connect/models/describe_data_table_attribute_response.py` |
| `DescribeDataTableAttributeErrorBody` | `amazon_connect/errors/describe_data_table_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.describe_instance_attribute

- **Route**: `GET /instance/{InstanceId}/attribute/{AttributeType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_attribute(instance_id: str, attribute_type: AttributeTypeVariantVqqcknOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `attribute_type`
- **Params**: `instance_id` — path `InstanceId` · `attribute_type` — path `AttributeType`
- **Returns (parsed)**: `DescribeInstanceAttributeResponse`
- **Returns (raw)**: `ApiResult[DescribeInstanceAttributeResponse, DescribeInstanceAttributeErrorBody]`
- **Error**: `DescribeInstanceAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttributeTypeVariantVqqcknOrStr` | `amazon_connect/models/enums/attribute_type_variant_vqqckn.py` |
| `DescribeInstanceAttributeResponse` | `amazon_connect/models/describe_instance_attribute_response.py` |
| `DescribeInstanceAttributeErrorBody` | `amazon_connect/errors/describe_instance_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.list_data_table_attributes

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/attributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_table_attributes(instance_id: str, data_table_id: str, *, next_token: str | None = None, max_results: int | None = None, body: DataTablesAttributesRequestListDataTableAttributes | DataTablesAttributesRequestListDataTableAttributesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListDataTableAttributesResponse`
- **Returns (raw)**: `ApiResult[ListDataTableAttributesResponse, ListDataTableAttributesErrorBody]`
- **Error**: `ListDataTableAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesAttributesRequestListDataTableAttributes` | `amazon_connect/models/data_tables_attributes_request_list_data_table_attributes.py` |
| `DataTablesAttributesRequestListDataTableAttributesDict` | `amazon_connect/models/data_tables_attributes_request_list_data_table_attributes.py` |
| `ListDataTableAttributesResponse` | `amazon_connect/models/list_data_table_attributes_response.py` |
| `ListDataTableAttributesErrorBody` | `amazon_connect/errors/list_data_table_attributes_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.list_instance_attributes

- **Route**: `GET /instance/{InstanceId}/attributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instance_attributes(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListInstanceAttributesResponse`
- **Returns (raw)**: `ApiResult[ListInstanceAttributesResponse, ListInstanceAttributesErrorBody]`
- **Error**: `ListInstanceAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInstanceAttributesResponse` | `amazon_connect/models/list_instance_attributes_response.py` |
| `ListInstanceAttributesErrorBody` | `amazon_connect/errors/list_instance_attributes_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.list_object_type_attributes

- **Route**: `GET /domains/{DomainName}/object-types/{ObjectTypeName}/attributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_object_type_attributes(domain_name: str, object_type_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListObjectTypeAttributesResponse`
- **Returns (raw)**: `ApiResult[ListObjectTypeAttributesResponse, ListObjectTypeAttributesErrorBody]`
- **Error**: `ListObjectTypeAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListObjectTypeAttributesResponse` | `amazon_connect/models/list_object_type_attributes_response.py` |
| `ListObjectTypeAttributesErrorBody` | `amazon_connect/errors/list_object_type_attributes_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.attributes.update_data_table_attribute

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/attributes/{AttributeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_data_table_attribute(instance_id: str, data_table_id: str, attribute_name: str, *, body: DataTablesAttributesAttributeNameRequest | DataTablesAttributesAttributeNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`, `attribute_name`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `attribute_name` — path `AttributeName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataTableAttributeResponse`
- **Returns (raw)**: `ApiResult[UpdateDataTableAttributeResponse, UpdateDataTableAttributeErrorBody]`
- **Error**: `UpdateDataTableAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesAttributesAttributeNameRequest` | `amazon_connect/models/data_tables_attributes_attribute_name_request.py` |
| `DataTablesAttributesAttributeNameRequestDict` | `amazon_connect/models/data_tables_attributes_attribute_name_request.py` |
| `UpdateDataTableAttributeResponse` | `amazon_connect/models/update_data_table_attribute_response.py` |
| `UpdateDataTableAttributeErrorBody` | `amazon_connect/errors/update_data_table_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attributes.update_instance_attribute

- **Route**: `POST /instance/{InstanceId}/attribute/{AttributeType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_instance_attribute(instance_id: str, attribute_type: AttributeTypeVariantVqqcknOrStr, *, body: InstanceAttributeRequest | InstanceAttributeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `attribute_type`
- **Params**: `instance_id` — path `InstanceId` · `attribute_type` — path `AttributeType` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateInstanceAttributeErrorBody]`
- **Error**: `UpdateInstanceAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttributeTypeVariantVqqcknOrStr` | `amazon_connect/models/enums/attribute_type_variant_vqqckn.py` |
| `InstanceAttributeRequest` | `amazon_connect/models/instance_attribute_request.py` |
| `InstanceAttributeRequestDict` | `amazon_connect/models/instance_attribute_request.py` |
| `UpdateInstanceAttributeErrorBody` | `amazon_connect/errors/update_instance_attribute_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

