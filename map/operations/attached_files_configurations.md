<!-- Generated file — do not edit; regenerated with the SDK. -->

# AttachedFilesConfigurations — operations

Accessor: `client.attached_files_configurations` · Source: `amazon_connect/apis/attached_files_configurations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.attached_files_configurations.describe_attached_files_configuration

- **Route**: `GET /attached-files-configurations/{InstanceId}/{AttachmentScope}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_attached_files_configuration(instance_id: str, attachment_scope: AttachmentScopeVariantRcsleiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `attachment_scope`
- **Params**: `instance_id` — path `InstanceId` · `attachment_scope` — path `AttachmentScope`
- **Returns (parsed)**: `DescribeAttachedFilesConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeAttachedFilesConfigurationResponse, DescribeAttachedFilesConfigurationErrorBody]`
- **Error**: `DescribeAttachedFilesConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachmentScopeVariantRcsleiOrStr` | `amazon_connect/models/enums/attachment_scope_variant_rcslei.py` |
| `DescribeAttachedFilesConfigurationResponse` | `amazon_connect/models/describe_attached_files_configuration_response.py` |
| `DescribeAttachedFilesConfigurationErrorBody` | `amazon_connect/errors/describe_attached_files_configuration_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attached_files_configurations.list_attached_files_configurations

- **Route**: `GET /attached-files-configurations/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_attached_files_configurations(instance_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAttachedFilesConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListAttachedFilesConfigurationsResponse, ListAttachedFilesConfigurationsErrorBody]`
- **Error**: `ListAttachedFilesConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAttachedFilesConfigurationsResponse` | `amazon_connect/models/list_attached_files_configurations_response.py` |
| `ListAttachedFilesConfigurationsErrorBody` | `amazon_connect/errors/list_attached_files_configurations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attached_files_configurations.update_attached_files_configuration

- **Route**: `POST /attached-files-configurations/{InstanceId}/{AttachmentScope}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_attached_files_configuration(instance_id: str, attachment_scope: AttachmentScopeVariantRcsleiOrStr, *, body: AttachedFilesConfigurationsRequest | AttachedFilesConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `attachment_scope`
- **Params**: `instance_id` — path `InstanceId` · `attachment_scope` — path `AttachmentScope` · `body` — JSON body
- **Returns (parsed)**: `UpdateAttachedFilesConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateAttachedFilesConfigurationResponse, UpdateAttachedFilesConfigurationErrorBody]`
- **Error**: `UpdateAttachedFilesConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachmentScopeVariantRcsleiOrStr` | `amazon_connect/models/enums/attachment_scope_variant_rcslei.py` |
| `AttachedFilesConfigurationsRequest` | `amazon_connect/models/attached_files_configurations_request.py` |
| `AttachedFilesConfigurationsRequestDict` | `amazon_connect/models/attached_files_configurations_request.py` |
| `UpdateAttachedFilesConfigurationResponse` | `amazon_connect/models/update_attached_files_configuration_response.py` |
| `UpdateAttachedFilesConfigurationErrorBody` | `amazon_connect/errors/update_attached_files_configuration_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

