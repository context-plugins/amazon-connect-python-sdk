<!-- Generated file — do not edit; regenerated with the SDK. -->

# Config — operations

Accessor: `client.config` · Source: `amazon_connect/apis/config.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.config.delete_connect_instance_config

- **Route**: `DELETE /connect-instance/{connectInstanceId}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_connect_instance_config(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteConnectInstanceConfigErrorBody]`
- **Error**: `DeleteConnectInstanceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `InvalidStateException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectInstanceConfigErrorBody` | `amazon_connect/errors/delete_connect_instance_config_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `InvalidStateException` | `amazon_connect/models/invalid_state_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.config.delete_connect_instance_config_amazon_connect_service_config_api

- **Route**: `DELETE /v2/connect-instance/{connectInstanceId}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_connect_instance_config_amazon_connect_service_config_api(connect_instance_id: str, *, campaign_deletion_policy: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `campaign_deletion_policy` — query `campaignDeletionPolicy`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteConnectInstanceConfigAmazonConnectServiceConfigApiErrorBody]`
- **Error**: `DeleteConnectInstanceConfigAmazonConnectServiceConfigApiErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `InvalidStateException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectInstanceConfigAmazonConnectServiceConfigApiErrorBody` | `amazon_connect/errors/delete_connect_instance_config_amazon_connect_service_config_api_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `InvalidStateException` | `amazon_connect/models/invalid_state_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.config.get_connect_instance_config

- **Route**: `GET /connect-instance/{connectInstanceId}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_connect_instance_config(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `GetConnectInstanceConfigResponse`
- **Returns (raw)**: `ApiResult[GetConnectInstanceConfigResponse, GetConnectInstanceConfigErrorBody]`
- **Error**: `GetConnectInstanceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectInstanceConfigResponse` | `amazon_connect/models/get_connect_instance_config_response.py` |
| `GetConnectInstanceConfigErrorBody` | `amazon_connect/errors/get_connect_instance_config_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.config.get_connect_instance_config1

- **Route**: `GET /v2/connect-instance/{connectInstanceId}/config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_connect_instance_config1(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `GetConnectInstanceConfigResponse`
- **Returns (raw)**: `ApiResult[GetConnectInstanceConfigResponse, GetConnectInstanceConfig1ErrorBody]`
- **Error**: `GetConnectInstanceConfig1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectInstanceConfigResponse` | `amazon_connect/models/get_connect_instance_config_response.py` |
| `GetConnectInstanceConfig1ErrorBody` | `amazon_connect/errors/get_connect_instance_config1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.config.update_quick_connect_config

- **Route**: `POST /quick-connects/{InstanceId}/{QuickConnectId}/config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_quick_connect_config(instance_id: str, quick_connect_id: str, *, body: QuickConnectsConfigRequest | QuickConnectsConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `quick_connect_id`
- **Params**: `instance_id` — path `InstanceId` · `quick_connect_id` — path `QuickConnectId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQuickConnectConfigErrorBody]`
- **Error**: `UpdateQuickConnectConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QuickConnectsConfigRequest` | `amazon_connect/models/quick_connects_config_request.py` |
| `QuickConnectsConfigRequestDict` | `amazon_connect/models/quick_connects_config_request.py` |
| `UpdateQuickConnectConfigErrorBody` | `amazon_connect/errors/update_quick_connect_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.config.update_user_config

- **Route**: `POST /users/{InstanceId}/{UserId}/config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_config(user_id: str, instance_id: str, *, body: UsersConfigRequest | UsersConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserConfigErrorBody]`
- **Error**: `UpdateUserConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersConfigRequest` | `amazon_connect/models/users_config_request.py` |
| `UsersConfigRequestDict` | `amazon_connect/models/users_config_request.py` |
| `UpdateUserConfigErrorBody` | `amazon_connect/errors/update_user_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

