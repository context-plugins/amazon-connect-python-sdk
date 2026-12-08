<!-- Generated file — do not edit; regenerated with the SDK. -->

# Stop — operations

Accessor: `client.stop` · Source: `amazon_connect/apis/stop.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stop.stop_campaign

- **Route**: `POST /campaigns/{id}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def stop_campaign(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, StopCampaignErrorBody]`
- **Error**: `StopCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopCampaignErrorBody` | `amazon_connect/errors/stop_campaign_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.stop.stop_campaign1

- **Route**: `POST /v2/campaigns/{id}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def stop_campaign1(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, StopCampaign1ErrorBody]`
- **Error**: `StopCampaign1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopCampaign1ErrorBody` | `amazon_connect/errors/stop_campaign1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.stop.stop_recommender

- **Route**: `PUT /domains/{DomainName}/recommenders/{RecommenderName}/stop`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def stop_recommender(domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_name` — path `RecommenderName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopRecommenderErrorBody]`
- **Error**: `StopRecommenderErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopRecommenderErrorBody` | `amazon_connect/errors/stop_recommender_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.stop.stop_upload_job

- **Route**: `PUT /domains/{DomainName}/upload-jobs/{JobId}/stop`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def stop_upload_job(domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `job_id`
- **Params**: `domain_name` — path `DomainName` · `job_id` — path `JobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopUploadJobErrorBody]`
- **Error**: `StopUploadJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopUploadJobErrorBody` | `amazon_connect/errors/stop_upload_job_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

