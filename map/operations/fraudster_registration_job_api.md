<!-- Generated file — do not edit; regenerated with the SDK. -->

# FraudsterRegistrationJobApi — operations

Accessor: `client.fraudster_registration_job_api` · Source: `amazon_connect/apis/fraudster_registration_job_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fraudster_registration_job_api.describe_fraudster_registration_job

- **Route**: `POST /#DescribeFraudsterRegistrationJob`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_fraudster_registration_job(x_amz_target: XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFraudsterRegistrationJobErrorBody]`
- **Error**: `DescribeFraudsterRegistrationJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_fraudster_registration_job_api.py` |
| `DescribeFraudsterRegistrationJobErrorBody` | `amazon_connect/errors/describe_fraudster_registration_job_error.py` |

### client.fraudster_registration_job_api.list_fraudster_registration_jobs

- **Route**: `POST /#ListFraudsterRegistrationJobs`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_fraudster_registration_jobs(x_amz_target: XAmzTargetListFraudsterRegistrationJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFraudsterRegistrationJobsErrorBody]`
- **Error**: `ListFraudsterRegistrationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFraudsterRegistrationJobsOrStr` | `amazon_connect/models/enums/x_amz_target_list_fraudster_registration_jobs.py` |
| `ListFraudsterRegistrationJobsErrorBody` | `amazon_connect/errors/list_fraudster_registration_jobs_error.py` |

### client.fraudster_registration_job_api.start_fraudster_registration_job

- **Route**: `POST /#StartFraudsterRegistrationJob`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def start_fraudster_registration_job(x_amz_target: XAmzTargetStartFraudsterRegistrationJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartFraudsterRegistrationJobErrorBody]`
- **Error**: `StartFraudsterRegistrationJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartFraudsterRegistrationJobOrStr` | `amazon_connect/models/enums/x_amz_target_start_fraudster_registration_job.py` |
| `StartFraudsterRegistrationJobErrorBody` | `amazon_connect/errors/start_fraudster_registration_job_error.py` |

