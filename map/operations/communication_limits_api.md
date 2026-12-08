<!-- Generated file — do not edit; regenerated with the SDK. -->

# CommunicationLimitsApi — operations

Accessor: `client.communication_limits_api` · Source: `amazon_connect/apis/communication_limits_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.communication_limits_api.delete_campaign_communication_limits

- **Route**: `DELETE /v2/campaigns/{id}/communication-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_campaign_communication_limits(id_: str, config: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `config`
- **Params**: `id_` — path `id` · `config` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCampaignCommunicationLimitsErrorBody]`
- **Error**: `DeleteCampaignCommunicationLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCampaignCommunicationLimitsErrorBody` | `amazon_connect/errors/delete_campaign_communication_limits_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.communication_limits_api.get_instance_communication_limits

- **Route**: `GET /v2/connect-instance/{connectInstanceId}/communication-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_instance_communication_limits(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `GetInstanceCommunicationLimitsResponse`
- **Returns (raw)**: `ApiResult[GetInstanceCommunicationLimitsResponse, GetInstanceCommunicationLimitsErrorBody]`
- **Error**: `GetInstanceCommunicationLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInstanceCommunicationLimitsResponse` | `amazon_connect/models/get_instance_communication_limits_response.py` |
| `GetInstanceCommunicationLimitsErrorBody` | `amazon_connect/errors/get_instance_communication_limits_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.communication_limits_api.put_instance_communication_limits

- **Route**: `PUT /v2/connect-instance/{connectInstanceId}/communication-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def put_instance_communication_limits(connect_instance_id: str, *, body: V2ConnectInstanceCommunicationLimitsRequest | V2ConnectInstanceCommunicationLimitsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PutInstanceCommunicationLimitsErrorBody]`
- **Error**: `PutInstanceCommunicationLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ConnectInstanceCommunicationLimitsRequest` | `amazon_connect/models/v2_connect_instance_communication_limits_request.py` |
| `V2ConnectInstanceCommunicationLimitsRequestDict` | `amazon_connect/models/v2_connect_instance_communication_limits_request.py` |
| `PutInstanceCommunicationLimitsErrorBody` | `amazon_connect/errors/put_instance_communication_limits_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.communication_limits_api.update_campaign_communication_limits

- **Route**: `POST /v2/campaigns/{id}/communication-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_communication_limits(id_: str, *, body: V2CampaignsCommunicationLimitsRequest | V2CampaignsCommunicationLimitsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignCommunicationLimitsErrorBody]`
- **Error**: `UpdateCampaignCommunicationLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsCommunicationLimitsRequest` | `amazon_connect/models/v2_campaigns_communication_limits_request.py` |
| `V2CampaignsCommunicationLimitsRequestDict` | `amazon_connect/models/v2_campaigns_communication_limits_request.py` |
| `UpdateCampaignCommunicationLimitsErrorBody` | `amazon_connect/errors/update_campaign_communication_limits_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

