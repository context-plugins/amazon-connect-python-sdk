<!-- Generated file — do not edit; regenerated with the SDK. -->

# Subscriptions — operations

Accessor: `client.subscriptions` · Source: `amazon_connect/apis/subscriptions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscriptions.delete_segment_subscription

- **Route**: `DELETE /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_segment_subscription(domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName`
- **Returns (parsed)**: `DeleteSegmentSubscriptionResponse`
- **Returns (raw)**: `ApiResult[DeleteSegmentSubscriptionResponse, DeleteSegmentSubscriptionErrorBody]`
- **Error**: `DeleteSegmentSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSegmentSubscriptionResponse` | `amazon_connect/models/delete_segment_subscription_response.py` |
| `DeleteSegmentSubscriptionErrorBody` | `amazon_connect/errors/delete_segment_subscription_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.subscriptions.get_segment_subscription

- **Route**: `GET /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_segment_subscription(domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName`
- **Returns (parsed)**: `GetSegmentSubscriptionResponse`
- **Returns (raw)**: `ApiResult[GetSegmentSubscriptionResponse, GetSegmentSubscriptionErrorBody]`
- **Error**: `GetSegmentSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSegmentSubscriptionResponse` | `amazon_connect/models/get_segment_subscription_response.py` |
| `GetSegmentSubscriptionErrorBody` | `amazon_connect/errors/get_segment_subscription_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.subscriptions.put_segment_subscription

- **Route**: `PUT /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_segment_subscription(domain_name: str, segment_definition_name: str, *, body: DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName` · `body` — JSON body
- **Returns (parsed)**: `PutSegmentSubscriptionResponse`
- **Returns (raw)**: `ApiResult[PutSegmentSubscriptionResponse, PutSegmentSubscriptionErrorBody]`
- **Error**: `PutSegmentSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsSegmentDefinitionsSubscriptionsRequest` | `amazon_connect/models/domains_segment_definitions_subscriptions_request.py` |
| `DomainsSegmentDefinitionsSubscriptionsRequestDict` | `amazon_connect/models/domains_segment_definitions_subscriptions_request.py` |
| `PutSegmentSubscriptionResponse` | `amazon_connect/models/put_segment_subscription_response.py` |
| `PutSegmentSubscriptionErrorBody` | `amazon_connect/errors/put_segment_subscription_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

