<!-- Generated file — do not edit; regenerated with the SDK. -->

# StorageConfig — operations

Accessor: `client.storage_config` · Source: `amazon_connect/apis/storage_config.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.storage_config.associate_instance_storage_config

- **Route**: `PUT /instance/{InstanceId}/storage-config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_instance_storage_config(instance_id: str, *, body: InstanceStorageConfigRequest | InstanceStorageConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `AssociateInstanceStorageConfigResponse`
- **Returns (raw)**: `ApiResult[AssociateInstanceStorageConfigResponse, AssociateInstanceStorageConfigErrorBody]`
- **Error**: `AssociateInstanceStorageConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceStorageConfigRequest` | `amazon_connect/models/instance_storage_config_request.py` |
| `InstanceStorageConfigRequestDict` | `amazon_connect/models/instance_storage_config_request.py` |
| `AssociateInstanceStorageConfigResponse` | `amazon_connect/models/associate_instance_storage_config_response.py` |
| `AssociateInstanceStorageConfigErrorBody` | `amazon_connect/errors/associate_instance_storage_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.storage_config.describe_instance_storage_config

- **Route**: `GET /instance/{InstanceId}/storage-config/{AssociationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_storage_config(instance_id: str, association_id: str, resource_type: ResourceTypeVariantZypxlpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `association_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `association_id` — path `AssociationId` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `DescribeInstanceStorageConfigResponse`
- **Returns (raw)**: `ApiResult[DescribeInstanceStorageConfigResponse, DescribeInstanceStorageConfigErrorBody]`
- **Error**: `DescribeInstanceStorageConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantZypxlpOrStr` | `amazon_connect/models/enums/resource_type_variant_zypxlp.py` |
| `DescribeInstanceStorageConfigResponse` | `amazon_connect/models/describe_instance_storage_config_response.py` |
| `DescribeInstanceStorageConfigErrorBody` | `amazon_connect/errors/describe_instance_storage_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.storage_config.disassociate_instance_storage_config

- **Route**: `DELETE /instance/{InstanceId}/storage-config/{AssociationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_instance_storage_config(instance_id: str, association_id: str, resource_type: ResourceTypeVariantZypxlpOrStr, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `association_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `association_id` — path `AssociationId` · `resource_type` — query `resourceType` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateInstanceStorageConfigErrorBody]`
- **Error**: `DisassociateInstanceStorageConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantZypxlpOrStr` | `amazon_connect/models/enums/resource_type_variant_zypxlp.py` |
| `DisassociateInstanceStorageConfigErrorBody` | `amazon_connect/errors/disassociate_instance_storage_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.storage_config.list_instance_storage_configs2

- **Route**: `GET /instance/{InstanceId}/storage-configs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instance_storage_configs2(instance_id: str, resource_type: ResourceTypeVariantZypxlpOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `resource_type` — query `resourceType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListInstanceStorageConfigsResponse`
- **Returns (raw)**: `ApiResult[ListInstanceStorageConfigsResponse, ListInstanceStorageConfigs2ErrorBody]`
- **Error**: `ListInstanceStorageConfigs2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantZypxlpOrStr` | `amazon_connect/models/enums/resource_type_variant_zypxlp.py` |
| `ListInstanceStorageConfigsResponse` | `amazon_connect/models/list_instance_storage_configs_response.py` |
| `ListInstanceStorageConfigs2ErrorBody` | `amazon_connect/errors/list_instance_storage_configs2_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.storage_config.update_instance_storage_config

- **Route**: `POST /instance/{InstanceId}/storage-config/{AssociationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_instance_storage_config(instance_id: str, association_id: str, resource_type: ResourceTypeVariantZypxlpOrStr, *, body: InstanceStorageConfigRequestUpdateInstanceStorageConfig | InstanceStorageConfigRequestUpdateInstanceStorageConfigDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `association_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `association_id` — path `AssociationId` · `resource_type` — query `resourceType` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateInstanceStorageConfigErrorBody]`
- **Error**: `UpdateInstanceStorageConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantZypxlpOrStr` | `amazon_connect/models/enums/resource_type_variant_zypxlp.py` |
| `InstanceStorageConfigRequestUpdateInstanceStorageConfig` | `amazon_connect/models/instance_storage_config_request_update_instance_storage_config.py` |
| `InstanceStorageConfigRequestUpdateInstanceStorageConfigDict` | `amazon_connect/models/instance_storage_config_request_update_instance_storage_config.py` |
| `UpdateInstanceStorageConfigErrorBody` | `amazon_connect/errors/update_instance_storage_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

