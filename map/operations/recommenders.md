<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recommenders — operations

Accessor: `client.recommenders` · Source: `amazon_connect/apis/recommenders.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recommenders.create_recommender

- **Route**: `POST /domains/{DomainName}/recommenders/{RecommenderName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_recommender(domain_name: str, recommender_name: str, *, body: DomainsRecommendersRequest | DomainsRecommendersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_name` — path `RecommenderName` · `body` — JSON body
- **Returns (parsed)**: `CreateRecommenderResponse`
- **Returns (raw)**: `ApiResult[CreateRecommenderResponse, CreateRecommenderErrorBody]`
- **Error**: `CreateRecommenderErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRecommendersRequest` | `amazon_connect/models/domains_recommenders_request.py` |
| `DomainsRecommendersRequestDict` | `amazon_connect/models/domains_recommenders_request.py` |
| `CreateRecommenderResponse` | `amazon_connect/models/create_recommender_response.py` |
| `CreateRecommenderErrorBody` | `amazon_connect/errors/create_recommender_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommenders.delete_recommender

- **Route**: `DELETE /domains/{DomainName}/recommenders/{RecommenderName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_recommender(domain_name: str, recommender_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_name` — path `RecommenderName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRecommenderErrorBody]`
- **Error**: `DeleteRecommenderErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecommenderErrorBody` | `amazon_connect/errors/delete_recommender_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommenders.get_recommender

- **Route**: `GET /domains/{DomainName}/recommenders/{RecommenderName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_recommender(domain_name: str, recommender_name: str, *, training_metrics_count: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_name` — path `RecommenderName` · `training_metrics_count` — query `training-metrics-count`
- **Returns (parsed)**: `GetRecommenderResponse`
- **Returns (raw)**: `ApiResult[GetRecommenderResponse, GetRecommenderErrorBody]`
- **Error**: `GetRecommenderErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRecommenderResponse` | `amazon_connect/models/get_recommender_response.py` |
| `GetRecommenderErrorBody` | `amazon_connect/errors/get_recommender_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommenders.list_recommenders

- **Route**: `GET /domains/{DomainName}/recommenders`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_recommenders(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListRecommendersResponse`
- **Returns (raw)**: `ApiResult[ListRecommendersResponse, ListRecommendersErrorBody]`
- **Error**: `ListRecommendersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecommendersResponse` | `amazon_connect/models/list_recommenders_response.py` |
| `ListRecommendersErrorBody` | `amazon_connect/errors/list_recommenders_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommenders.update_recommender

- **Route**: `PATCH /domains/{DomainName}/recommenders/{RecommenderName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_recommender(domain_name: str, recommender_name: str, *, body: DomainsRecommendersRequestUpdateRecommender | DomainsRecommendersRequestUpdateRecommenderDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_name` — path `RecommenderName` · `body` — JSON body
- **Returns (parsed)**: `UpdateRecommenderResponse`
- **Returns (raw)**: `ApiResult[UpdateRecommenderResponse, UpdateRecommenderErrorBody]`
- **Error**: `UpdateRecommenderErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRecommendersRequestUpdateRecommender` | `amazon_connect/models/domains_recommenders_request_update_recommender.py` |
| `DomainsRecommendersRequestUpdateRecommenderDict` | `amazon_connect/models/domains_recommenders_request_update_recommender.py` |
| `UpdateRecommenderResponse` | `amazon_connect/models/update_recommender_response.py` |
| `UpdateRecommenderErrorBody` | `amazon_connect/errors/update_recommender_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

