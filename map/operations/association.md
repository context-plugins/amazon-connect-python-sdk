<!-- Generated file — do not edit; regenerated with the SDK. -->

# Association — operations

Accessor: `client.association` · Source: `amazon_connect/apis/association.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.association.associate_analytics_data_set

- **Route**: `PUT /analytics-data/instance/{InstanceId}/association`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_analytics_data_set(instance_id: str, *, body: AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `AssociateAnalyticsDataSetResponse`
- **Returns (raw)**: `ApiResult[AssociateAnalyticsDataSetResponse, AssociateAnalyticsDataSetErrorBody]`
- **Error**: `AssociateAnalyticsDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyticsDataInstanceAssociationRequest` | `amazon_connect/models/analytics_data_instance_association_request.py` |
| `AnalyticsDataInstanceAssociationRequestDict` | `amazon_connect/models/analytics_data_instance_association_request.py` |
| `AssociateAnalyticsDataSetResponse` | `amazon_connect/models/associate_analytics_data_set_response.py` |
| `AssociateAnalyticsDataSetErrorBody` | `amazon_connect/errors/associate_analytics_data_set_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.association.batch_associate_analytics_data_set

- **Route**: `PUT /analytics-data/instance/{InstanceId}/associations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_associate_analytics_data_set(instance_id: str, *, body: AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `BatchAssociateAnalyticsDataSetResponse`
- **Returns (raw)**: `ApiResult[BatchAssociateAnalyticsDataSetResponse, BatchAssociateAnalyticsDataSetErrorBody]`
- **Error**: `BatchAssociateAnalyticsDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyticsDataInstanceAssociationsRequest` | `amazon_connect/models/analytics_data_instance_associations_request.py` |
| `AnalyticsDataInstanceAssociationsRequestDict` | `amazon_connect/models/analytics_data_instance_associations_request.py` |
| `BatchAssociateAnalyticsDataSetResponse` | `amazon_connect/models/batch_associate_analytics_data_set_response.py` |
| `BatchAssociateAnalyticsDataSetErrorBody` | `amazon_connect/errors/batch_associate_analytics_data_set_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.association.batch_disassociate_analytics_data_set

- **Route**: `POST /analytics-data/instance/{InstanceId}/associations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_disassociate_analytics_data_set(instance_id: str, *, body: AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `BatchDisassociateAnalyticsDataSetResponse`
- **Returns (raw)**: `ApiResult[BatchDisassociateAnalyticsDataSetResponse, BatchDisassociateAnalyticsDataSetErrorBody]`
- **Error**: `BatchDisassociateAnalyticsDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet` | `amazon_connect/models/analytics_data_instance_associations_request_batch_disassociate_analytics_data_set.py` |
| `AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict` | `amazon_connect/models/analytics_data_instance_associations_request_batch_disassociate_analytics_data_set.py` |
| `BatchDisassociateAnalyticsDataSetResponse` | `amazon_connect/models/batch_disassociate_analytics_data_set_response.py` |
| `BatchDisassociateAnalyticsDataSetErrorBody` | `amazon_connect/errors/batch_disassociate_analytics_data_set_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.association.create_data_integration_association

- **Route**: `POST /dataIntegrations/{DataIntegrationIdentifier}/associations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def create_data_integration_association(data_integration_identifier: str, *, body: DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_integration_identifier`
- **Params**: `data_integration_identifier` — path `DataIntegrationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateDataIntegrationAssociationResponse`
- **Returns (raw)**: `ApiResult[CreateDataIntegrationAssociationResponse, CreateDataIntegrationAssociationErrorBody]`
- **Error**: `CreateDataIntegrationAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ResourceQuotaExceededException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataIntegrationsAssociationsRequest` | `amazon_connect/models/data_integrations_associations_request.py` |
| `DataIntegrationsAssociationsRequestDict` | `amazon_connect/models/data_integrations_associations_request.py` |
| `CreateDataIntegrationAssociationResponse` | `amazon_connect/models/create_data_integration_association_response.py` |
| `CreateDataIntegrationAssociationErrorBody` | `amazon_connect/errors/create_data_integration_association_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ResourceQuotaExceededException` | `amazon_connect/models/resource_quota_exceeded_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.association.disassociate_analytics_data_set

- **Route**: `POST /analytics-data/instance/{InstanceId}/association`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_analytics_data_set(instance_id: str, *, body: AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateAnalyticsDataSetErrorBody]`
- **Error**: `DisassociateAnalyticsDataSetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet` | `amazon_connect/models/analytics_data_instance_association_request_disassociate_analytics_data_set.py` |
| `AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict` | `amazon_connect/models/analytics_data_instance_association_request_disassociate_analytics_data_set.py` |
| `DisassociateAnalyticsDataSetErrorBody` | `amazon_connect/errors/disassociate_analytics_data_set_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.association.list_analytics_data_associations

- **Route**: `GET /analytics-data/instance/{InstanceId}/association`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_analytics_data_associations(instance_id: str, *, data_set_id: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `data_set_id` — query `DataSetId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAnalyticsDataAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListAnalyticsDataAssociationsResponse, ListAnalyticsDataAssociationsErrorBody]`
- **Error**: `ListAnalyticsDataAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAnalyticsDataAssociationsResponse` | `amazon_connect/models/list_analytics_data_associations_response.py` |
| `ListAnalyticsDataAssociationsErrorBody` | `amazon_connect/errors/list_analytics_data_associations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.association.list_application_associations

- **Route**: `GET /applications/{ApplicationId}/associations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def list_application_associations(application_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `ApplicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListApplicationAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationAssociationsResponse, ListApplicationAssociationsErrorBody]`
- **Error**: `ListApplicationAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationAssociationsResponse` | `amazon_connect/models/list_application_associations_response.py` |
| `ListApplicationAssociationsErrorBody` | `amazon_connect/errors/list_application_associations_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.association.list_data_integration_associations

- **Route**: `GET /dataIntegrations/{DataIntegrationIdentifier}/associations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def list_data_integration_associations(data_integration_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_integration_identifier`
- **Params**: `data_integration_identifier` — path `DataIntegrationIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDataIntegrationAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListDataIntegrationAssociationsResponse, ListDataIntegrationAssociationsErrorBody]`
- **Error**: `ListDataIntegrationAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDataIntegrationAssociationsResponse` | `amazon_connect/models/list_data_integration_associations_response.py` |
| `ListDataIntegrationAssociationsErrorBody` | `amazon_connect/errors/list_data_integration_associations_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.association.list_event_integration_associations

- **Route**: `GET /eventIntegrations/{EventIntegrationName}/associations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def list_event_integration_associations(event_integration_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_integration_name`
- **Params**: `event_integration_name` — path `EventIntegrationName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListEventIntegrationAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListEventIntegrationAssociationsResponse, ListEventIntegrationAssociationsErrorBody]`
- **Error**: `ListEventIntegrationAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEventIntegrationAssociationsResponse` | `amazon_connect/models/list_event_integration_associations_response.py` |
| `ListEventIntegrationAssociationsErrorBody` | `amazon_connect/errors/list_event_integration_associations_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

### client.association.update_data_integration_association

- **Route**: `PATCH /dataIntegrations/{DataIntegrationIdentifier}/associations/{DataIntegrationAssociationIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_applications_api`
- **Signature**: `def update_data_integration_association(data_integration_identifier: str, data_integration_association_identifier: str, *, body: DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `data_integration_identifier`, `data_integration_association_identifier`
- **Params**: `data_integration_identifier` — path `DataIntegrationIdentifier` · `data_integration_association_identifier` — path `DataIntegrationAssociationIdentifier` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDataIntegrationAssociationErrorBody]`
- **Error**: `UpdateDataIntegrationAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `AppIntegrationsInvalidRequestException` [400] · `AccessDeniedException` [403] · `AppIntegrationsResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation` | `amazon_connect/models/data_integrations_associations_request_update_data_integration_association.py` |
| `DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict` | `amazon_connect/models/data_integrations_associations_request_update_data_integration_association.py` |
| `UpdateDataIntegrationAssociationErrorBody` | `amazon_connect/errors/update_data_integration_association_error.py` |
| `AppIntegrationsInvalidRequestException` | `amazon_connect/models/app_integrations_invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `AppIntegrationsResourceNotFoundException` | `amazon_connect/models/app_integrations_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceError` | `amazon_connect/models/internal_service_error.py` |

