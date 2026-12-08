<!-- Generated file — do not edit; regenerated with the SDK. -->

# Dataintegrations — operations

Accessor: `client.dataintegrations` · Source: `amazon_connect/apis/dataintegrations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dataintegrations.create_data_integration

- **Route**: `POST /dataIntegrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def create_data_integration(*, body: DataIntegrationsRequest | DataIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDataIntegrationResponse`
- **Returns (raw)**: `ApiResult[CreateDataIntegrationResponse, CreateDataIntegrationErrorBody]`
- **Error**: `CreateDataIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `DuplicateResourceException` [409] · `ResourceQuotaExceededException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataIntegrationsRequest` | `amazon_connect/models/data_integrations_request.py` |
| `DataIntegrationsRequestDict` | `amazon_connect/models/data_integrations_request.py` |
| `CreateDataIntegrationResponse` | `amazon_connect/models/create_data_integration_response.py` |
| `CreateDataIntegrationErrorBody` | `amazon_connect/errors/create_data_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ResourceQuotaExceededException` | `amazon_connect/models/resource_quota_exceeded_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.dataintegrations.delete_data_integration

- **Route**: `DELETE /dataIntegrations/{DataIntegrationIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def delete_data_integration(data_integration_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_integration_identifier`
- **Params**: `data_integration_identifier` — path `DataIntegrationIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDataIntegrationErrorBody]`
- **Error**: `DeleteDataIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataIntegrationErrorBody` | `amazon_connect/errors/delete_data_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.dataintegrations.get_data_integration

- **Route**: `GET /dataIntegrations/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def get_data_integration(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier`
- **Returns (parsed)**: `GetDataIntegrationResponse`
- **Returns (raw)**: `ApiResult[GetDataIntegrationResponse, GetDataIntegrationErrorBody]`
- **Error**: `GetDataIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataIntegrationResponse` | `amazon_connect/models/get_data_integration_response.py` |
| `GetDataIntegrationErrorBody` | `amazon_connect/errors/get_data_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.dataintegrations.list_data_integrations

- **Route**: `GET /dataIntegrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def list_data_integrations(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ListDataIntegrationsResponse, ListDataIntegrationsErrorBody]`
- **Error**: `ListDataIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataIntegrationsResponse` | `amazon_connect/models/list_data_integrations_response.py` |
| `ListDataIntegrationsErrorBody` | `amazon_connect/errors/list_data_integrations_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.dataintegrations.update_data_integration

- **Route**: `PATCH /dataIntegrations/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def update_data_integration(identifier: str, *, body: DataIntegrationsRequestUpdateDataIntegration | DataIntegrationsRequestUpdateDataIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDataIntegrationErrorBody]`
- **Error**: `UpdateDataIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataIntegrationsRequestUpdateDataIntegration` | `amazon_connect/models/data_integrations_request_update_data_integration.py` |
| `DataIntegrationsRequestUpdateDataIntegrationDict` | `amazon_connect/models/data_integrations_request_update_data_integration.py` |
| `UpdateDataIntegrationErrorBody` | `amazon_connect/errors/update_data_integration_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

