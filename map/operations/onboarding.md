<!-- Generated file — do not edit; regenerated with the SDK. -->

# Onboarding — operations

Accessor: `client.onboarding` · Source: `amazon_connect/apis/onboarding.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.onboarding.delete_instance_onboarding_job

- **Route**: `DELETE /connect-instance/{connectInstanceId}/onboarding`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_instance_onboarding_job(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteInstanceOnboardingJobErrorBody]`
- **Error**: `DeleteInstanceOnboardingJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `InvalidStateException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInstanceOnboardingJobErrorBody` | `amazon_connect/errors/delete_instance_onboarding_job_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `InvalidStateException` | `amazon_connect/models/invalid_state_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.onboarding.delete_instance_onboarding_job1

- **Route**: `DELETE /v2/connect-instance/{connectInstanceId}/onboarding`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_instance_onboarding_job1(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteInstanceOnboardingJob1ErrorBody]`
- **Error**: `DeleteInstanceOnboardingJob1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `InvalidStateException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteInstanceOnboardingJob1ErrorBody` | `amazon_connect/errors/delete_instance_onboarding_job1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `InvalidStateException` | `amazon_connect/models/invalid_state_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.onboarding.get_instance_onboarding_job_status

- **Route**: `GET /connect-instance/{connectInstanceId}/onboarding`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_instance_onboarding_job_status(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `GetInstanceOnboardingJobStatusResponse`
- **Returns (raw)**: `ApiResult[GetInstanceOnboardingJobStatusResponse, GetInstanceOnboardingJobStatusErrorBody]`
- **Error**: `GetInstanceOnboardingJobStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInstanceOnboardingJobStatusResponse` | `amazon_connect/models/get_instance_onboarding_job_status_response.py` |
| `GetInstanceOnboardingJobStatusErrorBody` | `amazon_connect/errors/get_instance_onboarding_job_status_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.onboarding.get_instance_onboarding_job_status1

- **Route**: `GET /v2/connect-instance/{connectInstanceId}/onboarding`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_instance_onboarding_job_status1(connect_instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId`
- **Returns (parsed)**: `GetInstanceOnboardingJobStatusResponse`
- **Returns (raw)**: `ApiResult[GetInstanceOnboardingJobStatusResponse, GetInstanceOnboardingJobStatus1ErrorBody]`
- **Error**: `GetInstanceOnboardingJobStatus1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetInstanceOnboardingJobStatusResponse` | `amazon_connect/models/get_instance_onboarding_job_status_response.py` |
| `GetInstanceOnboardingJobStatus1ErrorBody` | `amazon_connect/errors/get_instance_onboarding_job_status1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.onboarding.start_instance_onboarding_job

- **Route**: `PUT /connect-instance/{connectInstanceId}/onboarding`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def start_instance_onboarding_job(connect_instance_id: str, *, body: ConnectInstanceOnboardingRequest | ConnectInstanceOnboardingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `body` — JSON body
- **Returns (parsed)**: `StartInstanceOnboardingJobResponse`
- **Returns (raw)**: `ApiResult[StartInstanceOnboardingJobResponse, StartInstanceOnboardingJobErrorBody]`
- **Error**: `StartInstanceOnboardingJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectInstanceOnboardingRequest` | `amazon_connect/models/connect_instance_onboarding_request.py` |
| `ConnectInstanceOnboardingRequestDict` | `amazon_connect/models/connect_instance_onboarding_request.py` |
| `StartInstanceOnboardingJobResponse` | `amazon_connect/models/start_instance_onboarding_job_response.py` |
| `StartInstanceOnboardingJobErrorBody` | `amazon_connect/errors/start_instance_onboarding_job_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.onboarding.start_instance_onboarding_job1

- **Route**: `PUT /v2/connect-instance/{connectInstanceId}/onboarding`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def start_instance_onboarding_job1(connect_instance_id: str, *, body: V2ConnectInstanceOnboardingRequest | V2ConnectInstanceOnboardingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `body` — JSON body
- **Returns (parsed)**: `StartInstanceOnboardingJobResponse`
- **Returns (raw)**: `ApiResult[StartInstanceOnboardingJobResponse, StartInstanceOnboardingJob1ErrorBody]`
- **Error**: `StartInstanceOnboardingJob1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ConnectInstanceOnboardingRequest` | `amazon_connect/models/v2_connect_instance_onboarding_request.py` |
| `V2ConnectInstanceOnboardingRequestDict` | `amazon_connect/models/v2_connect_instance_onboarding_request.py` |
| `StartInstanceOnboardingJobResponse` | `amazon_connect/models/start_instance_onboarding_job_response.py` |
| `StartInstanceOnboardingJob1ErrorBody` | `amazon_connect/errors/start_instance_onboarding_job1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

