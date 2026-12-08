<!-- Generated file — do not edit; regenerated with the SDK. -->

# Integrations — operations

Accessor: `client.integrations` · Source: `amazon_connect/apis/integrations.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integrations.delete_connect_instance_integration

- **Route**: `POST /v2/connect-instance/{connectInstanceId}/integrations/delete`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_connect_instance_integration(connect_instance_id: str, *, body: V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteConnectInstanceIntegrationErrorBody]`
- **Error**: `DeleteConnectInstanceIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ConnectInstanceIntegrationsDeleteRequest` | `amazon_connect/models/v2_connect_instance_integrations_delete_request.py` |
| `V2ConnectInstanceIntegrationsDeleteRequestDict` | `amazon_connect/models/v2_connect_instance_integrations_delete_request.py` |
| `DeleteConnectInstanceIntegrationErrorBody` | `amazon_connect/errors/delete_connect_instance_integration_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.integrations.delete_integration

- **Route**: `POST /domains/{DomainName}/integrations/delete`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_integration(domain_name: str, *, body: DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `DeleteIntegrationResponse`
- **Returns (raw)**: `ApiResult[DeleteIntegrationResponse, DeleteIntegrationErrorBody]`
- **Error**: `DeleteIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsIntegrationsDeleteRequest` | `amazon_connect/models/domains_integrations_delete_request.py` |
| `DomainsIntegrationsDeleteRequestDict` | `amazon_connect/models/domains_integrations_delete_request.py` |
| `DeleteIntegrationResponse` | `amazon_connect/models/delete_integration_response.py` |
| `DeleteIntegrationErrorBody` | `amazon_connect/errors/delete_integration_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.integrations.get_integration

- **Route**: `POST /domains/{DomainName}/integrations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_integration(domain_name: str, *, body: DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `GetIntegrationResponse`
- **Returns (raw)**: `ApiResult[GetIntegrationResponse, GetIntegrationErrorBody]`
- **Error**: `GetIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsIntegrationsRequest` | `amazon_connect/models/domains_integrations_request.py` |
| `DomainsIntegrationsRequestDict` | `amazon_connect/models/domains_integrations_request.py` |
| `GetIntegrationResponse` | `amazon_connect/models/get_integration_response.py` |
| `GetIntegrationErrorBody` | `amazon_connect/errors/get_integration_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.integrations.list_account_integrations

- **Route**: `POST /integrations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_account_integrations(*, next_token: str | None = None, max_results: int | None = None, include_hidden: bool | None = None, body: IntegrationsRequest | IntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `next-token` · `max_results` — query `max-results` · `include_hidden` — query `include-hidden` · `body` — JSON body
- **Returns (parsed)**: `ListAccountIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ListAccountIntegrationsResponse, ListAccountIntegrationsErrorBody]`
- **Error**: `ListAccountIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationsRequest` | `amazon_connect/models/integrations_request.py` |
| `IntegrationsRequestDict` | `amazon_connect/models/integrations_request.py` |
| `ListAccountIntegrationsResponse` | `amazon_connect/models/list_account_integrations_response.py` |
| `ListAccountIntegrationsErrorBody` | `amazon_connect/errors/list_account_integrations_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.integrations.list_connect_instance_integrations

- **Route**: `GET /v2/connect-instance/{connectInstanceId}/integrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def list_connect_instance_integrations(connect_instance_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListConnectInstanceIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ListConnectInstanceIntegrationsResponse, ListConnectInstanceIntegrationsErrorBody]`
- **Error**: `ListConnectInstanceIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConnectInstanceIntegrationsResponse` | `amazon_connect/models/list_connect_instance_integrations_response.py` |
| `ListConnectInstanceIntegrationsErrorBody` | `amazon_connect/errors/list_connect_instance_integrations_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.integrations.list_integrations

- **Route**: `GET /domains/{DomainName}/integrations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_integrations(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, include_hidden: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results` · `include_hidden` — query `include-hidden`
- **Returns (parsed)**: `ListIntegrationsResponse`
- **Returns (raw)**: `ApiResult[ListIntegrationsResponse, ListIntegrationsErrorBody]`
- **Error**: `ListIntegrationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIntegrationsResponse` | `amazon_connect/models/list_integrations_response.py` |
| `ListIntegrationsErrorBody` | `amazon_connect/errors/list_integrations_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.integrations.put_connect_instance_integration

- **Route**: `PUT /v2/connect-instance/{connectInstanceId}/integrations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def put_connect_instance_integration(connect_instance_id: str, *, body: V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connect_instance_id`
- **Params**: `connect_instance_id` — path `connectInstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PutConnectInstanceIntegrationErrorBody]`
- **Error**: `PutConnectInstanceIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2ConnectInstanceIntegrationsRequest` | `amazon_connect/models/v2_connect_instance_integrations_request.py` |
| `V2ConnectInstanceIntegrationsRequestDict` | `amazon_connect/models/v2_connect_instance_integrations_request.py` |
| `PutConnectInstanceIntegrationErrorBody` | `amazon_connect/errors/put_connect_instance_integration_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.integrations.put_integration

- **Route**: `PUT /domains/{DomainName}/integrations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_integration(domain_name: str, *, body: DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `PutIntegrationResponse`
- **Returns (raw)**: `ApiResult[PutIntegrationResponse, PutIntegrationErrorBody]`
- **Error**: `PutIntegrationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsIntegrationsRequestPutIntegration` | `amazon_connect/models/domains_integrations_request_put_integration.py` |
| `DomainsIntegrationsRequestPutIntegrationDict` | `amazon_connect/models/domains_integrations_request_put_integration.py` |
| `PutIntegrationResponse` | `amazon_connect/models/put_integration_response.py` |
| `PutIntegrationErrorBody` | `amazon_connect/errors/put_integration_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

