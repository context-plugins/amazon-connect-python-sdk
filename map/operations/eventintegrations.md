<!-- Generated file — do not edit; regenerated with the SDK. -->

# Eventintegrations — operations

Accessor: `client.eventintegrations` · Source: `amazon_connect/apis/eventintegrations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.eventintegrations.create_event_integration

- **Route**: `POST /eventIntegrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def create_event_integration(*, body: EventIntegrationsRequest | EventIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateEventIntegrationResponse`
- **Returns (raw)**: `ApiResult[CreateEventIntegrationResponse, CreateEventIntegrationErrorBody]`
- **Error**: `CreateEventIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `DuplicateResourceException` [409] · `ResourceQuotaExceededException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventIntegrationsRequest` | `amazon_connect/models/event_integrations_request.py` |
| `EventIntegrationsRequestDict` | `amazon_connect/models/event_integrations_request.py` |
| `CreateEventIntegrationResponse` | `amazon_connect/models/create_event_integration_response.py` |
| `CreateEventIntegrationErrorBody` | `amazon_connect/errors/create_event_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ResourceQuotaExceededException` | `amazon_connect/models/resource_quota_exceeded_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.eventintegrations.delete_event_integration

- **Route**: `DELETE /eventIntegrations/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def delete_event_integration(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteEventIntegrationErrorBody]`
- **Error**: `DeleteEventIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEventIntegrationErrorBody` | `amazon_connect/errors/delete_event_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.eventintegrations.get_event_integration

- **Route**: `GET /eventIntegrations/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def get_event_integration(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `GetEventIntegrationResponse`
- **Returns (raw)**: `ApiResult[GetEventIntegrationResponse, GetEventIntegrationErrorBody]`
- **Error**: `GetEventIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventIntegrationResponse` | `amazon_connect/models/get_event_integration_response.py` |
| `GetEventIntegrationErrorBody` | `amazon_connect/errors/get_event_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.eventintegrations.list_event_integrations

- **Route**: `GET /eventIntegrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def list_event_integrations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListEventIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ListEventIntegrationsResponse, ListEventIntegrationsErrorBody]`
- **Error**: `ListEventIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEventIntegrationsResponse` | `amazon_connect/models/list_event_integrations_response.py` |
| `ListEventIntegrationsErrorBody` | `amazon_connect/errors/list_event_integrations_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.eventintegrations.update_event_integration

- **Route**: `PATCH /eventIntegrations/{Name}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def update_event_integration(name: str, *, body: EventIntegrationsRequestUpdateEventIntegration | EventIntegrationsRequestUpdateEventIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateEventIntegrationErrorBody]`
- **Error**: `UpdateEventIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventIntegrationsRequestUpdateEventIntegration` | `amazon_connect/models/event_integrations_request_update_event_integration.py` |
| `EventIntegrationsRequestUpdateEventIntegrationDict` | `amazon_connect/models/event_integrations_request_update_event_integration.py` |
| `UpdateEventIntegrationErrorBody` | `amazon_connect/errors/update_event_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

