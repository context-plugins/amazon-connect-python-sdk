<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_connect/apis/rules.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.create_rule

- **Route**: `POST /rules/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_rule(instance_id: str, *, body: RulesRequest | RulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateRuleResponse`
- **Returns (raw)**: `ApiResult[CreateRuleResponse, CreateRuleErrorBody]`
- **Error**: `CreateRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RulesRequest` | `amazon_connect/models/rules_request.py` |
| `RulesRequestDict` | `amazon_connect/models/rules_request.py` |
| `CreateRuleResponse` | `amazon_connect/models/create_rule_response.py` |
| `CreateRuleErrorBody` | `amazon_connect/errors/create_rule_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.rules.delete_rule

- **Route**: `DELETE /rules/{InstanceId}/{RuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_rule(instance_id: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `rule_id`
- **Params**: `instance_id` — path `InstanceId` · `rule_id` — path `RuleId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteRuleErrorBody]`
- **Error**: `DeleteRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRuleErrorBody` | `amazon_connect/errors/delete_rule_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.rules.describe_rule

- **Route**: `GET /rules/{InstanceId}/{RuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_rule(instance_id: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `rule_id`
- **Params**: `instance_id` — path `InstanceId` · `rule_id` — path `RuleId`
- **Returns (parsed)**: `DescribeRuleResponse`
- **Returns (raw)**: `ApiResult[DescribeRuleResponse, DescribeRuleErrorBody]`
- **Error**: `DescribeRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRuleResponse` | `amazon_connect/models/describe_rule_response.py` |
| `DescribeRuleErrorBody` | `amazon_connect/errors/describe_rule_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.rules.list_rules

- **Route**: `GET /rules/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_rules(instance_id: str, *, publish_status: PublishStatusListRulesOrStr | None = None, event_source_name: EventSourceNameListRulesOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `publish_status` — query `publishStatus` · `event_source_name` — query `eventSourceName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRulesResponse`
- **Returns (raw)**: `ApiResult[ListRulesResponse, ListRulesErrorBody]`
- **Error**: `ListRulesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PublishStatusListRulesOrStr` | `amazon_connect/models/enums/publish_status_list_rules.py` |
| `EventSourceNameListRulesOrStr` | `amazon_connect/models/enums/event_source_name_list_rules.py` |
| `ListRulesResponse` | `amazon_connect/models/list_rules_response.py` |
| `ListRulesErrorBody` | `amazon_connect/errors/list_rules_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.rules.update_rule

- **Route**: `PUT /rules/{InstanceId}/{RuleId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_rule(rule_id: str, instance_id: str, *, body: RulesRequestUpdateRule | RulesRequestUpdateRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_id`, `instance_id`
- **Params**: `rule_id` — path `RuleId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRuleErrorBody]`
- **Error**: `UpdateRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RulesRequestUpdateRule` | `amazon_connect/models/rules_request_update_rule.py` |
| `RulesRequestUpdateRuleDict` | `amazon_connect/models/rules_request_update_rule.py` |
| `UpdateRuleErrorBody` | `amazon_connect/errors/update_rule_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

