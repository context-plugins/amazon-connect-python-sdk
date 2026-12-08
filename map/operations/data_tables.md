<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataTables — operations

Accessor: `client.data_tables` · Source: `amazon_connect/apis/data_tables.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_tables.create_data_table

- **Route**: `PUT /data-tables/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_data_table(instance_id: str, *, body: DataTablesRequest | DataTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateDataTableResponse`
- **Returns (raw)**: `ApiResult[CreateDataTableResponse, CreateDataTableErrorBody]`
- **Error**: `CreateDataTableErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesRequest` | `amazon_connect/models/data_tables_request.py` |
| `DataTablesRequestDict` | `amazon_connect/models/data_tables_request.py` |
| `CreateDataTableResponse` | `amazon_connect/models/create_data_table_response.py` |
| `CreateDataTableErrorBody` | `amazon_connect/errors/create_data_table_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.data_tables.delete_data_table

- **Route**: `DELETE /data-tables/{InstanceId}/{DataTableId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_data_table(instance_id: str, data_table_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDataTableErrorBody]`
- **Error**: `DeleteDataTableErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataTableErrorBody` | `amazon_connect/errors/delete_data_table_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.data_tables.describe_data_table

- **Route**: `GET /data-tables/{InstanceId}/{DataTableId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_data_table(instance_id: str, data_table_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId`
- **Returns (parsed)**: `DescribeDataTableResponse`
- **Returns (raw)**: `ApiResult[DescribeDataTableResponse, DescribeDataTableErrorBody]`
- **Error**: `DescribeDataTableErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDataTableResponse` | `amazon_connect/models/describe_data_table_response.py` |
| `DescribeDataTableErrorBody` | `amazon_connect/errors/describe_data_table_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.data_tables.list_data_tables

- **Route**: `GET /data-tables/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_tables(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataTablesResponse`
- **Returns (raw)**: `ApiResult[ListDataTablesResponse, ListDataTablesErrorBody]`
- **Error**: `ListDataTablesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataTablesResponse` | `amazon_connect/models/list_data_tables_response.py` |
| `ListDataTablesErrorBody` | `amazon_connect/errors/list_data_tables_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.data_tables.update_data_table_metadata

- **Route**: `POST /data-tables/{InstanceId}/{DataTableId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_data_table_metadata(instance_id: str, data_table_id: str, *, body: DataTablesRequestUpdateDataTableMetadata | DataTablesRequestUpdateDataTableMetadataDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `data_table_id`
- **Params**: `instance_id` — path `InstanceId` · `data_table_id` — path `DataTableId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataTableMetadataResponse`
- **Returns (raw)**: `ApiResult[UpdateDataTableMetadataResponse, UpdateDataTableMetadataErrorBody]`
- **Error**: `UpdateDataTableMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataTablesRequestUpdateDataTableMetadata` | `amazon_connect/models/data_tables_request_update_data_table_metadata.py` |
| `DataTablesRequestUpdateDataTableMetadataDict` | `amazon_connect/models/data_tables_request_update_data_table_metadata.py` |
| `UpdateDataTableMetadataResponse` | `amazon_connect/models/update_data_table_metadata_response.py` |
| `UpdateDataTableMetadataErrorBody` | `amazon_connect/errors/update_data_table_metadata_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

