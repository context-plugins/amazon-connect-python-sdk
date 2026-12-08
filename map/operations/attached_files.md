<!-- Generated file — do not edit; regenerated with the SDK. -->

# AttachedFiles — operations

Accessor: `client.attached_files` · Source: `amazon_connect/apis/attached_files.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.attached_files.batch_get_attached_file_metadata

- **Route**: `POST /attached-files/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_attached_file_metadata(instance_id: str, associated_resource_arn: str, *, body: AttachedFilesRequest | AttachedFilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `associated_resource_arn`
- **Params**: `instance_id` — path `InstanceId` · `associated_resource_arn` — query `associatedResourceArn` · `body` — JSON body
- **Returns (parsed)**: `BatchGetAttachedFileMetadataResponse`
- **Returns (raw)**: `ApiResult[BatchGetAttachedFileMetadataResponse, BatchGetAttachedFileMetadataErrorBody]`
- **Error**: `BatchGetAttachedFileMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachedFilesRequest` | `amazon_connect/models/attached_files_request.py` |
| `AttachedFilesRequestDict` | `amazon_connect/models/attached_files_request.py` |
| `BatchGetAttachedFileMetadataResponse` | `amazon_connect/models/batch_get_attached_file_metadata_response.py` |
| `BatchGetAttachedFileMetadataErrorBody` | `amazon_connect/errors/batch_get_attached_file_metadata_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attached_files.complete_attached_file_upload

- **Route**: `POST /attached-files/{InstanceId}/{FileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def complete_attached_file_upload(instance_id: str, file_id: str, associated_resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `file_id`, `associated_resource_arn`
- **Params**: `instance_id` — path `InstanceId` · `file_id` — path `FileId` · `associated_resource_arn` — query `associatedResourceArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompleteAttachedFileUploadErrorBody]`
- **Error**: `CompleteAttachedFileUploadErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CompleteAttachedFileUploadErrorBody` | `amazon_connect/errors/complete_attached_file_upload_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attached_files.delete_attached_file

- **Route**: `DELETE /attached-files/{InstanceId}/{FileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_attached_file(instance_id: str, file_id: str, associated_resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `file_id`, `associated_resource_arn`
- **Params**: `instance_id` — path `InstanceId` · `file_id` — path `FileId` · `associated_resource_arn` — query `associatedResourceArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAttachedFileErrorBody]`
- **Error**: `DeleteAttachedFileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAttachedFileErrorBody` | `amazon_connect/errors/delete_attached_file_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attached_files.get_attached_file

- **Route**: `GET /attached-files/{InstanceId}/{FileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_attached_file(instance_id: str, file_id: str, associated_resource_arn: str, *, url_expiry_in_seconds: int | None = None, url_content_disposition: UrlContentDispositionOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `file_id`, `associated_resource_arn`
- **Params**: `instance_id` — path `InstanceId` · `file_id` — path `FileId` · `associated_resource_arn` — query `associatedResourceArn` · `url_expiry_in_seconds` — query `urlExpiryInSeconds` · `url_content_disposition` — query `urlContentDisposition`
- **Returns (parsed)**: `GetAttachedFileResponse`
- **Returns (raw)**: `ApiResult[GetAttachedFileResponse, GetAttachedFileErrorBody]`
- **Error**: `GetAttachedFileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UrlContentDispositionOrStr` | `amazon_connect/models/enums/url_content_disposition.py` |
| `GetAttachedFileResponse` | `amazon_connect/models/get_attached_file_response.py` |
| `GetAttachedFileErrorBody` | `amazon_connect/errors/get_attached_file_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.attached_files.start_attached_file_upload

- **Route**: `PUT /attached-files/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_attached_file_upload(instance_id: str, associated_resource_arn: str, *, body: AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `associated_resource_arn`
- **Params**: `instance_id` — path `InstanceId` · `associated_resource_arn` — query `associatedResourceArn` · `body` — JSON body
- **Returns (parsed)**: `StartAttachedFileUploadResponse`
- **Returns (raw)**: `ApiResult[StartAttachedFileUploadResponse, StartAttachedFileUploadErrorBody]`
- **Error**: `StartAttachedFileUploadErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachedFilesRequestStartAttachedFileUpload` | `amazon_connect/models/attached_files_request_start_attached_file_upload.py` |
| `AttachedFilesRequestStartAttachedFileUploadDict` | `amazon_connect/models/attached_files_request_start_attached_file_upload.py` |
| `StartAttachedFileUploadResponse` | `amazon_connect/models/start_attached_file_upload_response.py` |
| `StartAttachedFileUploadErrorBody` | `amazon_connect/errors/start_attached_file_upload_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

