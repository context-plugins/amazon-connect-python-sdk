<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `amazon_connect/apis/applications.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.create_application

- **Route**: `POST /applications`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApplicationResponse`
- **Returns (raw)**: `ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `DuplicateResourceException` [409] · `ResourceQuotaExceededException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequest` | `amazon_connect/models/applications_request.py` |
| `ApplicationsRequestDict` | `amazon_connect/models/applications_request.py` |
| `CreateApplicationResponse` | `amazon_connect/models/create_application_response.py` |
| `CreateApplicationErrorBody` | `amazon_connect/errors/create_application_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ResourceQuotaExceededException` | `amazon_connect/models/resource_quota_exceeded_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.applications.delete_application

- **Route**: `DELETE /applications/{Arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def delete_application(arn: str, *, force: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path `Arn` · `force` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationErrorBody` | `amazon_connect/errors/delete_application_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.applications.get_application

- **Route**: `GET /applications/{Arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def get_application(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path `Arn`
- **Returns (parsed)**: `GetApplicationResponse`
- **Returns (raw)**: `ApiResult[GetApplicationResponse, GetApplicationErrorBody]`
- **Error**: `GetApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApplicationResponse` | `amazon_connect/models/get_application_response.py` |
| `GetApplicationErrorBody` | `amazon_connect/errors/get_application_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.applications.list_applications

- **Route**: `GET /applications`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def list_applications(*, next_token: str | None = None, max_results: int | None = None, application_type: ApplicationTypeListApplicationsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `application_type` — query `applicationType`
- **Returns (parsed)**: `ListApplicationsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationTypeListApplicationsOrStr` | `amazon_connect/models/enums/application_type_list_applications.py` |
| `ListApplicationsResponse` | `amazon_connect/models/list_applications_response.py` |
| `ListApplicationsErrorBody` | `amazon_connect/errors/list_applications_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.applications.update_application

- **Route**: `PATCH /applications/{Arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def update_application(arn: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path `Arn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequestUpdateApplication` | `amazon_connect/models/applications_request_update_application.py` |
| `ApplicationsRequestUpdateApplicationDict` | `amazon_connect/models/applications_request_update_application.py` |
| `UpdateApplicationErrorBody` | `amazon_connect/errors/update_application_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

