<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_connect/apis/tags.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_connect/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_connect/errors/list_tags_for_resource_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.tags.list_tags_for_resource1

- **Route**: `GET /v2/tags/{arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def list_tags_for_resource1(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `ConnectCampaignsListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ConnectCampaignsListTagsForResourceResponse, ListTagsForResource1ErrorBody]`
- **Error**: `ListTagsForResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectCampaignsListTagsForResourceResponse` | `amazon_connect/models/connect_campaigns_list_tags_for_resource_response.py` |
| `ListTagsForResource1ErrorBody` | `amazon_connect/errors/list_tags_for_resource1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.tags.list_tags_for_resource_amazon_connect_service_tags_api

- **Route**: `GET /tags/{arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_tags_for_resource_amazon_connect_service_tags_api(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `CasesListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[CasesListTagsForResourceResponse, ListTagsForResourceAmazonConnectServiceTagsApiErrorBody]`
- **Error**: `ListTagsForResourceAmazonConnectServiceTagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CasesListTagsForResourceResponse` | `amazon_connect/models/cases_list_tags_for_resource_response.py` |
| `ListTagsForResourceAmazonConnectServiceTagsApiErrorBody` | `amazon_connect/errors/list_tags_for_resource_amazon_connect_service_tags_api_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.tags.list_tags_for_resource_amazon_connect_service_tags_api_post

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_tags_for_resource_amazon_connect_service_tags_api_post(x_amz_target: XAmzTargetAmazonConnectServiceTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody]`
- **Error**: `ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceTagsApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_tags_api.py` |
| `ListTagsForResourceAmazonConnectServiceTagsApiPostErrorBody` | `amazon_connect/errors/list_tags_for_resource_amazon_connect_service_tags_api_post_error.py` |

### client.tags.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_connect/models/tags_request.py` |
| `TagsRequestDict` | `amazon_connect/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_connect/errors/tag_resource_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.tags.tag_resource1

- **Route**: `POST /v2/tags/{arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def tag_resource1(arn: str, *, body: V2TagsRequest | V2TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TagResource1ErrorBody]`
- **Error**: `TagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2TagsRequest` | `amazon_connect/models/v2_tags_request.py` |
| `V2TagsRequestDict` | `amazon_connect/models/v2_tags_request.py` |
| `TagResource1ErrorBody` | `amazon_connect/errors/tag_resource1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.tags.tag_resource_amazon_connect_service_tags_api

- **Route**: `POST /tags/{arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def tag_resource_amazon_connect_service_tags_api(arn: str, *, body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TagResourceAmazonConnectServiceTagsApiErrorBody]`
- **Error**: `TagResourceAmazonConnectServiceTagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequestTagResource` | `amazon_connect/models/tags_request_tag_resource.py` |
| `TagsRequestTagResourceDict` | `amazon_connect/models/tags_request_tag_resource.py` |
| `TagResourceAmazonConnectServiceTagsApiErrorBody` | `amazon_connect/errors/tag_resource_amazon_connect_service_tags_api_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_connect/errors/untag_resource_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.tags.untag_resource1

- **Route**: `DELETE /v2/tags/{arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def untag_resource1(arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`, `tag_keys`
- **Params**: `arn` — path · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UntagResource1ErrorBody]`
- **Error**: `UntagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResource1ErrorBody` | `amazon_connect/errors/untag_resource1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.tags.untag_resource_amazon_connect_service_tags_api

- **Route**: `DELETE /tags/{arn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def untag_resource_amazon_connect_service_tags_api(arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`, `tag_keys`
- **Params**: `arn` — path · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UntagResourceAmazonConnectServiceTagsApiErrorBody]`
- **Error**: `UntagResourceAmazonConnectServiceTagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceAmazonConnectServiceTagsApiErrorBody` | `amazon_connect/errors/untag_resource_amazon_connect_service_tags_api_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

