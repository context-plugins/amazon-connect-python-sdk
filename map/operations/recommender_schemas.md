<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecommenderSchemas — operations

Accessor: `client.recommender_schemas` · Source: `amazon_connect/apis/recommender_schemas.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recommender_schemas.create_recommender_schema

- **Route**: `POST /domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_recommender_schema(domain_name: str, recommender_schema_name: str, *, body: DomainsRecommenderSchemasRequest | DomainsRecommenderSchemasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_schema_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_schema_name` — path `RecommenderSchemaName` · `body` — JSON body
- **Returns (parsed)**: `CreateRecommenderSchemaResponse`
- **Returns (raw)**: `ApiResult[CreateRecommenderSchemaResponse, CreateRecommenderSchemaErrorBody]`
- **Error**: `CreateRecommenderSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRecommenderSchemasRequest` | `amazon_connect/models/domains_recommender_schemas_request.py` |
| `DomainsRecommenderSchemasRequestDict` | `amazon_connect/models/domains_recommender_schemas_request.py` |
| `CreateRecommenderSchemaResponse` | `amazon_connect/models/create_recommender_schema_response.py` |
| `CreateRecommenderSchemaErrorBody` | `amazon_connect/errors/create_recommender_schema_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommender_schemas.delete_recommender_schema

- **Route**: `DELETE /domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_recommender_schema(domain_name: str, recommender_schema_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_schema_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_schema_name` — path `RecommenderSchemaName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRecommenderSchemaErrorBody]`
- **Error**: `DeleteRecommenderSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecommenderSchemaErrorBody` | `amazon_connect/errors/delete_recommender_schema_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommender_schemas.get_recommender_schema

- **Route**: `GET /domains/{DomainName}/recommender-schemas/{RecommenderSchemaName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_recommender_schema(domain_name: str, recommender_schema_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `recommender_schema_name`
- **Params**: `domain_name` — path `DomainName` · `recommender_schema_name` — path `RecommenderSchemaName`
- **Returns (parsed)**: `GetRecommenderSchemaResponse`
- **Returns (raw)**: `ApiResult[GetRecommenderSchemaResponse, GetRecommenderSchemaErrorBody]`
- **Error**: `GetRecommenderSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRecommenderSchemaResponse` | `amazon_connect/models/get_recommender_schema_response.py` |
| `GetRecommenderSchemaErrorBody` | `amazon_connect/errors/get_recommender_schema_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.recommender_schemas.list_recommender_schemas

- **Route**: `GET /domains/{DomainName}/recommender-schemas`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_recommender_schemas(domain_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListRecommenderSchemasResponse`
- **Returns (raw)**: `ApiResult[ListRecommenderSchemasResponse, ListRecommenderSchemasErrorBody]`
- **Error**: `ListRecommenderSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecommenderSchemasResponse` | `amazon_connect/models/list_recommender_schemas_response.py` |
| `ListRecommenderSchemasErrorBody` | `amazon_connect/errors/list_recommender_schemas_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

