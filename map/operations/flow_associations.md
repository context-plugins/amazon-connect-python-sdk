<!-- Generated file — do not edit; regenerated with the SDK. -->

# FlowAssociations — operations

Accessor: `client.flow_associations` · Source: `amazon_connect/apis/flow_associations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.flow_associations.associate_flow

- **Route**: `PUT /flow-associations/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_flow(instance_id: str, *, body: FlowAssociationsRequest | FlowAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateFlowErrorBody]`
- **Error**: `AssociateFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowAssociationsRequest` | `amazon_connect/models/flow_associations_request.py` |
| `FlowAssociationsRequestDict` | `amazon_connect/models/flow_associations_request.py` |
| `AssociateFlowErrorBody` | `amazon_connect/errors/associate_flow_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.flow_associations.disassociate_flow

- **Route**: `DELETE /flow-associations/{InstanceId}/{ResourceId}/{ResourceType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_flow(instance_id: str, resource_id: str, resource_type: ResourceTypeVariantJuscbeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `resource_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `resource_id` — path `ResourceId` · `resource_type` — path `ResourceType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateFlowErrorBody]`
- **Error**: `DisassociateFlowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantJuscbeOrStr` | `amazon_connect/models/enums/resource_type_variant_juscbe.py` |
| `DisassociateFlowErrorBody` | `amazon_connect/errors/disassociate_flow_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.flow_associations.get_flow_association

- **Route**: `GET /flow-associations/{InstanceId}/{ResourceId}/{ResourceType}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_flow_association(instance_id: str, resource_id: str, resource_type: ResourceTypeVariantJuscbeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `resource_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `resource_id` — path `ResourceId` · `resource_type` — path `ResourceType`
- **Returns (parsed)**: `GetFlowAssociationResponse`
- **Returns (raw)**: `ApiResult[GetFlowAssociationResponse, GetFlowAssociationErrorBody]`
- **Error**: `GetFlowAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantJuscbeOrStr` | `amazon_connect/models/enums/resource_type_variant_juscbe.py` |
| `GetFlowAssociationResponse` | `amazon_connect/models/get_flow_association_response.py` |
| `GetFlowAssociationErrorBody` | `amazon_connect/errors/get_flow_association_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

