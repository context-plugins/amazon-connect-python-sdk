<!-- Generated file — do not edit; regenerated with the SDK. -->

# Values — operations

Accessor: `client.values` · Source: `amazon_connect/apis/values.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.values.batch_create_data_table_value

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_create_data_table_value(instance_id: str, data_table_id: str, *, body: DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `BatchCreateDataTableValueResponse`
- **Returns (raw)**: `ApiResult[BatchCreateDataTableValueResponse, BatchCreateDataTableValueErrorBody]`
- **Error**: `BatchCreateDataTableValueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesCreateRequest` | `amazon_connect/models/data_tables_values_create_request.py` |
| `DataTablesValuesCreateRequestDict` | `amazon_connect/models/data_tables_values_create_request.py` |
| `BatchCreateDataTableValueResponse` | `amazon_connect/models/batch_create_data_table_value_response.py` |
| `BatchCreateDataTableValueErrorBody` | `amazon_connect/errors/batch_create_data_table_value_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.batch_delete_data_table_value

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_data_table_value(instance_id: str, data_table_id: str, *, body: DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteDataTableValueResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteDataTableValueResponse, BatchDeleteDataTableValueErrorBody]`
- **Error**: `BatchDeleteDataTableValueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesDeleteRequest` | `amazon_connect/models/data_tables_values_delete_request.py` |
| `DataTablesValuesDeleteRequestDict` | `amazon_connect/models/data_tables_values_delete_request.py` |
| `BatchDeleteDataTableValueResponse` | `amazon_connect/models/batch_delete_data_table_value_response.py` |
| `BatchDeleteDataTableValueErrorBody` | `amazon_connect/errors/batch_delete_data_table_value_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.batch_describe_data_table_value

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/describe`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_describe_data_table_value(instance_id: str, data_table_id: str, *, body: DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `BatchDescribeDataTableValueResponse`
- **Returns (raw)**: `ApiResult[BatchDescribeDataTableValueResponse, BatchDescribeDataTableValueErrorBody]`
- **Error**: `BatchDescribeDataTableValueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesDescribeRequest` | `amazon_connect/models/data_tables_values_describe_request.py` |
| `DataTablesValuesDescribeRequestDict` | `amazon_connect/models/data_tables_values_describe_request.py` |
| `BatchDescribeDataTableValueResponse` | `amazon_connect/models/batch_describe_data_table_value_response.py` |
| `BatchDescribeDataTableValueErrorBody` | `amazon_connect/errors/batch_describe_data_table_value_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.batch_update_data_table_value

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_update_data_table_value(instance_id: str, data_table_id: str, *, body: DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `BatchUpdateDataTableValueResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateDataTableValueResponse, BatchUpdateDataTableValueErrorBody]`
- **Error**: `BatchUpdateDataTableValueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesUpdateRequest` | `amazon_connect/models/data_tables_values_update_request.py` |
| `DataTablesValuesUpdateRequestDict` | `amazon_connect/models/data_tables_values_update_request.py` |
| `BatchUpdateDataTableValueResponse` | `amazon_connect/models/batch_update_data_table_value_response.py` |
| `BatchUpdateDataTableValueErrorBody` | `amazon_connect/errors/batch_update_data_table_value_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.evaluate_data_table_values

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/evaluate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def evaluate_data_table_values(instance_id: str, data_table_id: str, *, next_token: str | None = None, max_results: int | None = None, body: DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `EvaluateDataTableValuesResponse`
- **Returns (raw)**: `ApiResult[EvaluateDataTableValuesResponse, EvaluateDataTableValuesErrorBody]`
- **Error**: `EvaluateDataTableValuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesEvaluateRequest` | `amazon_connect/models/data_tables_values_evaluate_request.py` |
| `DataTablesValuesEvaluateRequestDict` | `amazon_connect/models/data_tables_values_evaluate_request.py` |
| `EvaluateDataTableValuesResponse` | `amazon_connect/models/evaluate_data_table_values_response.py` |
| `EvaluateDataTableValuesErrorBody` | `amazon_connect/errors/evaluate_data_table_values_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.list_data_table_primary_values

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/list-primary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_table_primary_values(instance_id: str, data_table_id: str, *, next_token: str | None = None, max_results: int | None = None, body: DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListDataTablePrimaryValuesResponse`
- **Returns (raw)**: `ApiResult[ListDataTablePrimaryValuesResponse, ListDataTablePrimaryValuesErrorBody]`
- **Error**: `ListDataTablePrimaryValuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesListPrimaryRequest` | `amazon_connect/models/data_tables_values_list_primary_request.py` |
| `DataTablesValuesListPrimaryRequestDict` | `amazon_connect/models/data_tables_values_list_primary_request.py` |
| `ListDataTablePrimaryValuesResponse` | `amazon_connect/models/list_data_table_primary_values_response.py` |
| `ListDataTablePrimaryValuesErrorBody` | `amazon_connect/errors/list_data_table_primary_values_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.list_data_table_values

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_table_values(instance_id: str, data_table_id: str, *, next_token: str | None = None, max_results: int | None = None, body: DataTablesValuesListRequest | DataTablesValuesListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListDataTableValuesResponse`
- **Returns (raw)**: `ApiResult[ListDataTableValuesResponse, ListDataTableValuesErrorBody]`
- **Error**: `ListDataTableValuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesListRequest` | `amazon_connect/models/data_tables_values_list_request.py` |
| `DataTablesValuesListRequestDict` | `amazon_connect/models/data_tables_values_list_request.py` |
| `ListDataTableValuesResponse` | `amazon_connect/models/list_data_table_values_response.py` |
| `ListDataTableValuesErrorBody` | `amazon_connect/errors/list_data_table_values_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.values.list_object_type_attribute_values

- **Route**: `GET /domains/{DomainName}/object-types/{ObjectTypeName}/attributes/{AttributeName}/values`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_object_type_attribute_values(domain_name: str, object_type_name: str, attribute_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`, `attribute_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName` · `attribute_name` — path `AttributeName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListObjectTypeAttributeValuesResponse`
- **Returns (raw)**: `ApiResult[ListObjectTypeAttributeValuesResponse, ListObjectTypeAttributeValuesErrorBody]`
- **Error**: `ListObjectTypeAttributeValuesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListObjectTypeAttributeValuesResponse` | `amazon_connect/models/list_object_type_attribute_values_response.py` |
| `ListObjectTypeAttributeValuesErrorBody` | `amazon_connect/errors/list_object_type_attribute_values_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.values.list_profile_attribute_values

- **Route**: `GET /domains/{DomainName}/profile-attributes/{AttributeName}/values`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_profile_attribute_values(domain_name: str, attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `attribute_name`
- **Params**: `domain_name` — path `DomainName` · `attribute_name` — path `AttributeName`
- **Returns (parsed)**: `ProfileAttributeValuesResponse`
- **Returns (raw)**: `ApiResult[ProfileAttributeValuesResponse, ListProfileAttributeValuesErrorBody]`
- **Error**: `ListProfileAttributeValuesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileAttributeValuesResponse` | `amazon_connect/models/profile_attribute_values_response.py` |
| `ListProfileAttributeValuesErrorBody` | `amazon_connect/errors/list_profile_attribute_values_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.values.update_data_table_primary_values

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}/values/update-primary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_data_table_primary_values(instance_id: str, data_table_id: str, *, body: DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataTablePrimaryValuesResponse`
- **Returns (raw)**: `ApiResult[UpdateDataTablePrimaryValuesResponse, UpdateDataTablePrimaryValuesErrorBody]`
- **Error**: `UpdateDataTablePrimaryValuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesValuesUpdatePrimaryRequest` | `amazon_connect/models/data_tables_values_update_primary_request.py` |
| `DataTablesValuesUpdatePrimaryRequestDict` | `amazon_connect/models/data_tables_values_update_primary_request.py` |
| `UpdateDataTablePrimaryValuesResponse` | `amazon_connect/models/update_data_table_primary_values_response.py` |
| `UpdateDataTablePrimaryValuesErrorBody` | `amazon_connect/errors/update_data_table_primary_values_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

