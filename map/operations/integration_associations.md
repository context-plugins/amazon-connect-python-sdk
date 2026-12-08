<!-- Generated file — do not edit; regenerated with the SDK. -->

# IntegrationAssociations — operations

Accessor: `client.integration_associations` · Source: `amazon_connect/apis/integration_associations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integration_associations.create_integration_association

- **Route**: `PUT /instance/{InstanceId}/integration-associations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_integration_association(instance_id: str, *, body: InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateIntegrationAssociationResponse`
- **Returns (raw)**: `ApiResult[CreateIntegrationAssociationResponse, CreateIntegrationAssociationErrorBody]`
- **Error**: `CreateIntegrationAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceIntegrationAssociationsRequest` | `amazon_connect/models/instance_integration_associations_request.py` |
| `InstanceIntegrationAssociationsRequestDict` | `amazon_connect/models/instance_integration_associations_request.py` |
| `CreateIntegrationAssociationResponse` | `amazon_connect/models/create_integration_association_response.py` |
| `CreateIntegrationAssociationErrorBody` | `amazon_connect/errors/create_integration_association_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.integration_associations.delete_integration_association

- **Route**: `DELETE /instance/{InstanceId}/integration-associations/{IntegrationAssociationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_integration_association(instance_id: str, integration_association_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `integration_association_id`
- **Params**: `instance_id` — path `InstanceId` · `integration_association_id` — path `IntegrationAssociationId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteIntegrationAssociationErrorBody]`
- **Error**: `DeleteIntegrationAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteIntegrationAssociationErrorBody` | `amazon_connect/errors/delete_integration_association_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.integration_associations.list_integration_associations

- **Route**: `GET /instance/{InstanceId}/integration-associations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_integration_associations(instance_id: str, *, integration_type: IntegrationTypeListIntegrationAssociationsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, integration_arn: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `integration_type` — query `integrationType` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `integration_arn` — query `integrationArn`
- **Returns (parsed)**: `ListIntegrationAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListIntegrationAssociationsResponse, ListIntegrationAssociationsErrorBody]`
- **Error**: `ListIntegrationAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationTypeListIntegrationAssociationsOrStr` | `amazon_connect/models/enums/integration_type_list_integration_associations.py` |
| `ListIntegrationAssociationsResponse` | `amazon_connect/models/list_integration_associations_response.py` |
| `ListIntegrationAssociationsErrorBody` | `amazon_connect/errors/list_integration_associations_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

