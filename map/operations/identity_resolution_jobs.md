<!-- Generated file — do not edit; regenerated with the SDK. -->

# IdentityResolutionJobs — operations

Accessor: `client.identity_resolution_jobs` · Source: `amazon_connect/apis/identity_resolution_jobs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.identity_resolution_jobs.get_auto_merging_preview

- **Route**: `POST /domains/{DomainName}/identity-resolution-jobs/auto-merging-preview`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_auto_merging_preview(domain_name: str, *, body: DomainsIdentityResolutionJobsAutoMergingPreviewRequest | DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `GetAutoMergingPreviewResponse`
- **Returns (raw)**: `ApiResult[GetAutoMergingPreviewResponse, GetAutoMergingPreviewErrorBody]`
- **Error**: `GetAutoMergingPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsIdentityResolutionJobsAutoMergingPreviewRequest` | `amazon_connect/models/domains_identity_resolution_jobs_auto_merging_preview_request.py` |
| `DomainsIdentityResolutionJobsAutoMergingPreviewRequestDict` | `amazon_connect/models/domains_identity_resolution_jobs_auto_merging_preview_request.py` |
| `GetAutoMergingPreviewResponse` | `amazon_connect/models/get_auto_merging_preview_response.py` |
| `GetAutoMergingPreviewErrorBody` | `amazon_connect/errors/get_auto_merging_preview_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.identity_resolution_jobs.get_identity_resolution_job

- **Route**: `GET /domains/{DomainName}/identity-resolution-jobs/{JobId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_identity_resolution_job(domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `job_id`
- **Params**: `domain_name` — path `DomainName` · `job_id` — path `JobId`
- **Returns (parsed)**: `GetIdentityResolutionJobResponse`
- **Returns (raw)**: `ApiResult[GetIdentityResolutionJobResponse, GetIdentityResolutionJobErrorBody]`
- **Error**: `GetIdentityResolutionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdentityResolutionJobResponse` | `amazon_connect/models/get_identity_resolution_job_response.py` |
| `GetIdentityResolutionJobErrorBody` | `amazon_connect/errors/get_identity_resolution_job_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.identity_resolution_jobs.list_identity_resolution_jobs

- **Route**: `GET /domains/{DomainName}/identity-resolution-jobs`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_identity_resolution_jobs(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `ListIdentityResolutionJobsResponse`
- **Returns (raw)**: `ApiResult[ListIdentityResolutionJobsResponse, ListIdentityResolutionJobsErrorBody]`
- **Error**: `ListIdentityResolutionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdentityResolutionJobsResponse` | `amazon_connect/models/list_identity_resolution_jobs_response.py` |
| `ListIdentityResolutionJobsErrorBody` | `amazon_connect/errors/list_identity_resolution_jobs_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

