<!-- Generated file — do not edit; regenerated with the SDK. -->

# NameApi — operations

Accessor: `client.name_api` · Source: `amazon_connect/apis/name_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.name_api.update_campaign_name

- **Route**: `POST /campaigns/{id}/name`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_name(id_: str, *, body: CampaignsNameRequest | CampaignsNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignNameErrorBody]`
- **Error**: `UpdateCampaignNameErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsNameRequest` | `amazon_connect/models/campaigns_name_request.py` |
| `CampaignsNameRequestDict` | `amazon_connect/models/campaigns_name_request.py` |
| `UpdateCampaignNameErrorBody` | `amazon_connect/errors/update_campaign_name_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.name_api.update_campaign_name1

- **Route**: `POST /v2/campaigns/{id}/name`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_name1(id_: str, *, body: V2CampaignsNameRequest | V2CampaignsNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignName1ErrorBody]`
- **Error**: `UpdateCampaignName1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsNameRequest` | `amazon_connect/models/v2_campaigns_name_request.py` |
| `V2CampaignsNameRequestDict` | `amazon_connect/models/v2_campaigns_name_request.py` |
| `UpdateCampaignName1ErrorBody` | `amazon_connect/errors/update_campaign_name1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.name_api.update_contact_flow_name

- **Route**: `POST /contact-flows/{InstanceId}/{ContactFlowId}/name`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_flow_name(instance_id: str, contact_flow_id: str, *, body: ContactFlowsNameRequest | ContactFlowsNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactFlowNameErrorBody]`
- **Error**: `UpdateContactFlowNameErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactFlowsNameRequest` | `amazon_connect/models/contact_flows_name_request.py` |
| `ContactFlowsNameRequestDict` | `amazon_connect/models/contact_flows_name_request.py` |
| `UpdateContactFlowNameErrorBody` | `amazon_connect/errors/update_contact_flow_name_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.name_api.update_queue_name

- **Route**: `POST /queues/{InstanceId}/{QueueId}/name`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_queue_name(instance_id: str, queue_id: str, *, body: QueuesNameRequest | QueuesNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQueueNameErrorBody]`
- **Error**: `UpdateQueueNameErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesNameRequest` | `amazon_connect/models/queues_name_request.py` |
| `QueuesNameRequestDict` | `amazon_connect/models/queues_name_request.py` |
| `UpdateQueueNameErrorBody` | `amazon_connect/errors/update_queue_name_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.name_api.update_quick_connect_name

- **Route**: `POST /quick-connects/{InstanceId}/{QuickConnectId}/name`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_quick_connect_name(instance_id: str, quick_connect_id: str, *, body: QuickConnectsNameRequest | QuickConnectsNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `quick_connect_id`
- **Params**: `instance_id` — path `InstanceId` · `quick_connect_id` — path `QuickConnectId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQuickConnectNameErrorBody]`
- **Error**: `UpdateQuickConnectNameErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QuickConnectsNameRequest` | `amazon_connect/models/quick_connects_name_request.py` |
| `QuickConnectsNameRequestDict` | `amazon_connect/models/quick_connects_name_request.py` |
| `UpdateQuickConnectNameErrorBody` | `amazon_connect/errors/update_quick_connect_name_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.name_api.update_routing_profile_name

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/name`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_routing_profile_name(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesNameRequest | RoutingProfilesNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRoutingProfileNameErrorBody]`
- **Error**: `UpdateRoutingProfileNameErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesNameRequest` | `amazon_connect/models/routing_profiles_name_request.py` |
| `RoutingProfilesNameRequestDict` | `amazon_connect/models/routing_profiles_name_request.py` |
| `UpdateRoutingProfileNameErrorBody` | `amazon_connect/errors/update_routing_profile_name_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.name_api.update_user_hierarchy_group_name

- **Route**: `POST /user-hierarchy-groups/{InstanceId}/{HierarchyGroupId}/name`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_hierarchy_group_name(hierarchy_group_id: str, instance_id: str, *, body: UserHierarchyGroupsNameRequest | UserHierarchyGroupsNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `hierarchy_group_id`, `instance_id`
- **Params**: `hierarchy_group_id` — path `HierarchyGroupId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserHierarchyGroupNameErrorBody]`
- **Error**: `UpdateUserHierarchyGroupNameErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserHierarchyGroupsNameRequest` | `amazon_connect/models/user_hierarchy_groups_name_request.py` |
| `UserHierarchyGroupsNameRequestDict` | `amazon_connect/models/user_hierarchy_groups_name_request.py` |
| `UpdateUserHierarchyGroupNameErrorBody` | `amazon_connect/errors/update_user_hierarchy_group_name_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

