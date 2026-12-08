<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecommenderFilters — operations

Accessor: `client.recommender_filters` · Source: `amazon_connect/apis/recommender_filters.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recommender_filters.create_recommender_filter

- **Route**: `POST /domains/{DomainName}/recommender-filters/{RecommenderFilterName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_recommender_filter(domain_name: str, recommender_filter_name: str, *, body: DomainsRecommenderFiltersRequest | DomainsRecommenderFiltersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_filter_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_filter_name` — path `RecommenderFilterName` · `body` — JSON body
- **Returns (parsed)**: `CreateRecommenderFilterResponse`
- **Returns (raw)**: `ApiResult[CreateRecommenderFilterResponse, CreateRecommenderFilterErrorBody]`
- **Error**: `CreateRecommenderFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRecommenderFiltersRequest` | `amazon_connect/models/domains_recommender_filters_request.py` |
| `DomainsRecommenderFiltersRequestDict` | `amazon_connect/models/domains_recommender_filters_request.py` |
| `CreateRecommenderFilterResponse` | `amazon_connect/models/create_recommender_filter_response.py` |
| `CreateRecommenderFilterErrorBody` | `amazon_connect/errors/create_recommender_filter_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommender_filters.delete_recommender_filter

- **Route**: `DELETE /domains/{DomainName}/recommender-filters/{RecommenderFilterName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_recommender_filter(domain_name: str, recommender_filter_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_filter_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_filter_name` — path `RecommenderFilterName`
- **Returns (parsed)**: `DeleteRecommenderFilterResponse`
- **Returns (raw)**: `ApiResult[DeleteRecommenderFilterResponse, DeleteRecommenderFilterErrorBody]`
- **Error**: `DeleteRecommenderFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecommenderFilterResponse` | `amazon_connect/models/delete_recommender_filter_response.py` |
| `DeleteRecommenderFilterErrorBody` | `amazon_connect/errors/delete_recommender_filter_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommender_filters.get_recommender_filter

- **Route**: `GET /domains/{DomainName}/recommender-filters/{RecommenderFilterName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_recommender_filter(domain_name: str, recommender_filter_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_filter_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_filter_name` — path `RecommenderFilterName`
- **Returns (parsed)**: `GetRecommenderFilterResponse`
- **Returns (raw)**: `ApiResult[GetRecommenderFilterResponse, GetRecommenderFilterErrorBody]`
- **Error**: `GetRecommenderFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRecommenderFilterResponse` | `amazon_connect/models/get_recommender_filter_response.py` |
| `GetRecommenderFilterErrorBody` | `amazon_connect/errors/get_recommender_filter_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommender_filters.list_recommender_filters

- **Route**: `GET /domains/{DomainName}/recommender-filters`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_recommender_filters(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListRecommenderFiltersResponse`
- **Returns (raw)**: `ApiResult[ListRecommenderFiltersResponse, ListRecommenderFiltersErrorBody]`
- **Error**: `ListRecommenderFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecommenderFiltersResponse` | `amazon_connect/models/list_recommender_filters_response.py` |
| `ListRecommenderFiltersErrorBody` | `amazon_connect/errors/list_recommender_filters_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

