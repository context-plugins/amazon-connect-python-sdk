<!-- Generated file — do not edit; regenerated with the SDK. -->

# SpeakerEnrollmentJobApi — operations

Accessor: `client.speaker_enrollment_job_api` · Source: `amazon_connect/apis/speaker_enrollment_job_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.speaker_enrollment_job_api.describe_speaker_enrollment_job

- **Route**: `POST /#DescribeSpeakerEnrollmentJob`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_speaker_enrollment_job(x_amz_target: XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSpeakerEnrollmentJobErrorBody]`
- **Error**: `DescribeSpeakerEnrollmentJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_speaker_enrollment_job_api.py` |
| `DescribeSpeakerEnrollmentJobErrorBody` | `amazon_connect/errors/describe_speaker_enrollment_job_error.py` |

### client.speaker_enrollment_job_api.list_speaker_enrollment_jobs

- **Route**: `POST /#ListSpeakerEnrollmentJobs`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_speaker_enrollment_jobs(x_amz_target: XAmzTargetListSpeakerEnrollmentJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSpeakerEnrollmentJobsErrorBody]`
- **Error**: `ListSpeakerEnrollmentJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSpeakerEnrollmentJobsOrStr` | `amazon_connect/models/enums/x_amz_target_list_speaker_enrollment_jobs.py` |
| `ListSpeakerEnrollmentJobsErrorBody` | `amazon_connect/errors/list_speaker_enrollment_jobs_error.py` |

### client.speaker_enrollment_job_api.start_speaker_enrollment_job

- **Route**: `POST /#StartSpeakerEnrollmentJob`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def start_speaker_enrollment_job(x_amz_target: XAmzTargetStartSpeakerEnrollmentJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartSpeakerEnrollmentJobErrorBody]`
- **Error**: `StartSpeakerEnrollmentJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartSpeakerEnrollmentJobOrStr` | `amazon_connect/models/enums/x_amz_target_start_speaker_enrollment_job.py` |
| `StartSpeakerEnrollmentJobErrorBody` | `amazon_connect/errors/start_speaker_enrollment_job_error.py` |

