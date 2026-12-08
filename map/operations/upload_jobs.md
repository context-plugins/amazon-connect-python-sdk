<!-- Generated file — do not edit; regenerated with the SDK. -->

# UploadJobs — operations

Accessor: `client.upload_jobs` · Source: `amazon_connect/apis/upload_jobs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.upload_jobs.create_upload_job

- **Route**: `POST /domains/{DomainName}/upload-jobs`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_upload_job(domain_name: str, *, body: DomainsUploadJobsRequest | DomainsUploadJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CreateUploadJobResponse`
- **Returns (raw)**: `ApiResult[CreateUploadJobResponse, CreateUploadJobErrorBody]`
- **Error**: `CreateUploadJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsUploadJobsRequest` | `amazon_connect/models/domains_upload_jobs_request.py` |
| `DomainsUploadJobsRequestDict` | `amazon_connect/models/domains_upload_jobs_request.py` |
| `CreateUploadJobResponse` | `amazon_connect/models/create_upload_job_response.py` |
| `CreateUploadJobErrorBody` | `amazon_connect/errors/create_upload_job_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.upload_jobs.get_upload_job

- **Route**: `GET /domains/{DomainName}/upload-jobs/{JobId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_upload_job(domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `job_id`
- **Params**: `domain_name` — path `DomainName` · `job_id` — path `JobId`
- **Returns (parsed)**: `GetUploadJobResponse`
- **Returns (raw)**: `ApiResult[GetUploadJobResponse, GetUploadJobErrorBody]`
- **Error**: `GetUploadJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUploadJobResponse` | `amazon_connect/models/get_upload_job_response.py` |
| `GetUploadJobErrorBody` | `amazon_connect/errors/get_upload_job_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.upload_jobs.list_upload_jobs

- **Route**: `GET /domains/{DomainName}/upload-jobs`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_upload_jobs(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListUploadJobsResponse`
- **Returns (raw)**: `ApiResult[ListUploadJobsResponse, ListUploadJobsErrorBody]`
- **Error**: `ListUploadJobsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUploadJobsResponse` | `amazon_connect/models/list_upload_jobs_response.py` |
| `ListUploadJobsErrorBody` | `amazon_connect/errors/list_upload_jobs_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.upload_jobs.start_upload_job

- **Route**: `PUT /domains/{DomainName}/upload-jobs/{JobId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_upload_job(domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `job_id`
- **Params**: `domain_name` — path `DomainName` · `job_id` — path `JobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartUploadJobErrorBody]`
- **Error**: `StartUploadJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartUploadJobErrorBody` | `amazon_connect/errors/start_upload_job_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

