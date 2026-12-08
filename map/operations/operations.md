<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_connect/apis/operations.py` · 197 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.activate_evaluation_form

- **Route**: `POST /evaluation-forms/{InstanceId}/{EvaluationFormId}/activate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def activate_evaluation_form(instance_id: str, evaluation_form_id: str, *, body: EvaluationFormsActivateRequest | EvaluationFormsActivateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `body` — JSON body
- **Returns (parsed)**: `ActivateEvaluationFormResponse`
- **Returns (raw)**: `ApiResult[ActivateEvaluationFormResponse, ActivateEvaluationFormErrorBody]`
- **Error**: `ActivateEvaluationFormErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationFormsActivateRequest` | `amazon_connect/models/evaluation_forms_activate_request.py` |
| `EvaluationFormsActivateRequestDict` | `amazon_connect/models/evaluation_forms_activate_request.py` |
| `ActivateEvaluationFormResponse` | `amazon_connect/models/activate_evaluation_form_response.py` |
| `ActivateEvaluationFormErrorBody` | `amazon_connect/errors/activate_evaluation_form_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_approved_origin

- **Route**: `PUT /instance/{InstanceId}/approved-origin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_approved_origin(instance_id: str, *, body: InstanceApprovedOriginRequest | InstanceApprovedOriginRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateApprovedOriginErrorBody]`
- **Error**: `AssociateApprovedOriginErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceApprovedOriginRequest` | `amazon_connect/models/instance_approved_origin_request.py` |
| `InstanceApprovedOriginRequestDict` | `amazon_connect/models/instance_approved_origin_request.py` |
| `AssociateApprovedOriginErrorBody` | `amazon_connect/errors/associate_approved_origin_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_bot

- **Route**: `PUT /instance/{InstanceId}/bot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_bot(instance_id: str, *, body: InstanceBotRequest | InstanceBotRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateBotErrorBody]`
- **Error**: `AssociateBotErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceBotRequest` | `amazon_connect/models/instance_bot_request.py` |
| `InstanceBotRequestDict` | `amazon_connect/models/instance_bot_request.py` |
| `AssociateBotErrorBody` | `amazon_connect/errors/associate_bot_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_contact_with_user

- **Route**: `POST /contacts/{InstanceId}/{ContactId}/associate-user`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_contact_with_user(instance_id: str, contact_id: str, *, body: ContactsAssociateUserRequest | ContactsAssociateUserRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateContactWithUserErrorBody]`
- **Error**: `AssociateContactWithUserErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsAssociateUserRequest` | `amazon_connect/models/contacts_associate_user_request.py` |
| `ContactsAssociateUserRequestDict` | `amazon_connect/models/contacts_associate_user_request.py` |
| `AssociateContactWithUserErrorBody` | `amazon_connect/errors/associate_contact_with_user_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_default_vocabulary

- **Route**: `PUT /default-vocabulary/{InstanceId}/{LanguageCode}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_default_vocabulary(instance_id: str, language_code: LanguageCodeAssociateDefaultVocabularyOrStr, *, body: DefaultVocabularyRequest | DefaultVocabularyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `language_code`
- **Params**: `instance_id` — path `InstanceId` · `language_code` — path `LanguageCode` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateDefaultVocabularyErrorBody]`
- **Error**: `AssociateDefaultVocabularyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LanguageCodeAssociateDefaultVocabularyOrStr` | `amazon_connect/models/enums/language_code_associate_default_vocabulary.py` |
| `DefaultVocabularyRequest` | `amazon_connect/models/default_vocabulary_request.py` |
| `DefaultVocabularyRequestDict` | `amazon_connect/models/default_vocabulary_request.py` |
| `AssociateDefaultVocabularyErrorBody` | `amazon_connect/errors/associate_default_vocabulary_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_email_address_alias

- **Route**: `POST /email-addresses/{InstanceId}/{EmailAddressId}/associate-alias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_email_address_alias(email_address_id: str, instance_id: str, *, body: EmailAddressesAssociateAliasRequest | EmailAddressesAssociateAliasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `email_address_id`, `instance_id`
- **Params**: `email_address_id` — path `EmailAddressId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateEmailAddressAliasErrorBody]`
- **Error**: `AssociateEmailAddressAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EmailAddressesAssociateAliasRequest` | `amazon_connect/models/email_addresses_associate_alias_request.py` |
| `EmailAddressesAssociateAliasRequestDict` | `amazon_connect/models/email_addresses_associate_alias_request.py` |
| `AssociateEmailAddressAliasErrorBody` | `amazon_connect/errors/associate_email_address_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_hours_of_operations

- **Route**: `POST /hours-of-operations/{InstanceId}/{HoursOfOperationId}/associate-hours`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_hours_of_operations(instance_id: str, hours_of_operation_id: str, *, body: HoursOfOperationsAssociateHoursRequest | HoursOfOperationsAssociateHoursRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateHoursOfOperationsErrorBody]`
- **Error**: `AssociateHoursOfOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HoursOfOperationsAssociateHoursRequest` | `amazon_connect/models/hours_of_operations_associate_hours_request.py` |
| `HoursOfOperationsAssociateHoursRequestDict` | `amazon_connect/models/hours_of_operations_associate_hours_request.py` |
| `AssociateHoursOfOperationsErrorBody` | `amazon_connect/errors/associate_hours_of_operations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_lambda_function

- **Route**: `PUT /instance/{InstanceId}/lambda-function`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_lambda_function(instance_id: str, *, body: InstanceLambdaFunctionRequest | InstanceLambdaFunctionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateLambdaFunctionErrorBody]`
- **Error**: `AssociateLambdaFunctionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceLambdaFunctionRequest` | `amazon_connect/models/instance_lambda_function_request.py` |
| `InstanceLambdaFunctionRequestDict` | `amazon_connect/models/instance_lambda_function_request.py` |
| `AssociateLambdaFunctionErrorBody` | `amazon_connect/errors/associate_lambda_function_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_lex_bot

- **Route**: `PUT /instance/{InstanceId}/lex-bot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_lex_bot(instance_id: str, *, body: InstanceLexBotRequest | InstanceLexBotRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateLexBotErrorBody]`
- **Error**: `AssociateLexBotErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceLexBotRequest` | `amazon_connect/models/instance_lex_bot_request.py` |
| `InstanceLexBotRequestDict` | `amazon_connect/models/instance_lex_bot_request.py` |
| `AssociateLexBotErrorBody` | `amazon_connect/errors/associate_lex_bot_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_queue_email_addresses

- **Route**: `POST /queues/{InstanceId}/{QueueId}/associate-email-addresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_queue_email_addresses(instance_id: str, queue_id: str, *, body: QueuesAssociateEmailAddressesRequest | QueuesAssociateEmailAddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateQueueEmailAddressesErrorBody]`
- **Error**: `AssociateQueueEmailAddressesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesAssociateEmailAddressesRequest` | `amazon_connect/models/queues_associate_email_addresses_request.py` |
| `QueuesAssociateEmailAddressesRequestDict` | `amazon_connect/models/queues_associate_email_addresses_request.py` |
| `AssociateQueueEmailAddressesErrorBody` | `amazon_connect/errors/associate_queue_email_addresses_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_queue_quick_connects

- **Route**: `POST /queues/{InstanceId}/{QueueId}/associate-quick-connects`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_queue_quick_connects(instance_id: str, queue_id: str, *, body: QueuesAssociateQuickConnectsRequest | QueuesAssociateQuickConnectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateQueueQuickConnectsErrorBody]`
- **Error**: `AssociateQueueQuickConnectsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesAssociateQuickConnectsRequest` | `amazon_connect/models/queues_associate_quick_connects_request.py` |
| `QueuesAssociateQuickConnectsRequestDict` | `amazon_connect/models/queues_associate_quick_connects_request.py` |
| `AssociateQueueQuickConnectsErrorBody` | `amazon_connect/errors/associate_queue_quick_connects_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_routing_profile_queues

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/associate-queues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_routing_profile_queues(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesAssociateQueuesRequest | RoutingProfilesAssociateQueuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateRoutingProfileQueuesErrorBody]`
- **Error**: `AssociateRoutingProfileQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesAssociateQueuesRequest` | `amazon_connect/models/routing_profiles_associate_queues_request.py` |
| `RoutingProfilesAssociateQueuesRequestDict` | `amazon_connect/models/routing_profiles_associate_queues_request.py` |
| `AssociateRoutingProfileQueuesErrorBody` | `amazon_connect/errors/associate_routing_profile_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_security_key

- **Route**: `PUT /instance/{InstanceId}/security-key`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_security_key(instance_id: str, *, body: InstanceSecurityKeyRequest | InstanceSecurityKeyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `AssociateSecurityKeyResponse`
- **Returns (raw)**: `ApiResult[AssociateSecurityKeyResponse, AssociateSecurityKeyErrorBody]`
- **Error**: `AssociateSecurityKeyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceSecurityKeyRequest` | `amazon_connect/models/instance_security_key_request.py` |
| `InstanceSecurityKeyRequestDict` | `amazon_connect/models/instance_security_key_request.py` |
| `AssociateSecurityKeyResponse` | `amazon_connect/models/associate_security_key_response.py` |
| `AssociateSecurityKeyErrorBody` | `amazon_connect/errors/associate_security_key_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_security_profiles

- **Route**: `POST /associate-security-profiles/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_security_profiles(instance_id: str, *, body: AssociateSecurityProfilesRequest | AssociateSecurityProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateSecurityProfilesErrorBody]`
- **Error**: `AssociateSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateSecurityProfilesRequest` | `amazon_connect/models/associate_security_profiles_request.py` |
| `AssociateSecurityProfilesRequestDict` | `amazon_connect/models/associate_security_profiles_request.py` |
| `AssociateSecurityProfilesErrorBody` | `amazon_connect/errors/associate_security_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_user_proficiencies

- **Route**: `POST /users/{InstanceId}/{UserId}/associate-proficiencies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_user_proficiencies(instance_id: str, user_id: str, *, body: UsersAssociateProficienciesRequest | UsersAssociateProficienciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `user_id` — path `UserId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AssociateUserProficienciesErrorBody]`
- **Error**: `AssociateUserProficienciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersAssociateProficienciesRequest` | `amazon_connect/models/users_associate_proficiencies_request.py` |
| `UsersAssociateProficienciesRequestDict` | `amazon_connect/models/users_associate_proficiencies_request.py` |
| `AssociateUserProficienciesErrorBody` | `amazon_connect/errors/associate_user_proficiencies_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.associate_workspace

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/associate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_workspace(instance_id: str, workspace_id: str, *, body: WorkspacesAssociateRequest | WorkspacesAssociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `AssociateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[AssociateWorkspaceResponse, AssociateWorkspaceErrorBody]`
- **Error**: `AssociateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `DuplicateResourceException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesAssociateRequest` | `amazon_connect/models/workspaces_associate_request.py` |
| `WorkspacesAssociateRequestDict` | `amazon_connect/models/workspaces_associate_request.py` |
| `AssociateWorkspaceResponse` | `amazon_connect/models/associate_workspace_response.py` |
| `AssociateWorkspaceErrorBody` | `amazon_connect/errors/associate_workspace_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `DuplicateResourceException` | `amazon_connect/models/duplicate_resource_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.batch_create_related_item

- **Route**: `POST /cases:batchCreateRelatedItem`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def batch_create_related_item(*, body: CasesBatchCreateRelatedItemRequest | CasesBatchCreateRelatedItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchCreateRelatedItemResponse`
- **Returns (raw)**: `ApiResult[BatchCreateRelatedItemResponse, BatchCreateRelatedItemErrorBody]`
- **Error**: `BatchCreateRelatedItemErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CasesBatchCreateRelatedItemRequest` | `amazon_connect/models/cases_batch_create_related_item_request.py` |
| `CasesBatchCreateRelatedItemRequestDict` | `amazon_connect/models/cases_batch_create_related_item_request.py` |
| `BatchCreateRelatedItemResponse` | `amazon_connect/models/batch_create_related_item_response.py` |
| `BatchCreateRelatedItemErrorBody` | `amazon_connect/errors/batch_create_related_item_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.batch_get_calculated_attribute_for_profile

- **Route**: `POST /domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}/batch-get-for-profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def batch_get_calculated_attribute_for_profile(calculated_attribute_name: str, domain_name: str, *, body: DomainsCalculatedAttributesBatchGetForProfilesRequest | DomainsCalculatedAttributesBatchGetForProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calculated_attribute_name`, `domain_name`
- **Params**: `calculated_attribute_name` — path `CalculatedAttributeName` · `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `BatchGetCalculatedAttributeForProfileResponse`
- **Returns (raw)**: `ApiResult[BatchGetCalculatedAttributeForProfileResponse, BatchGetCalculatedAttributeForProfileErrorBody]`
- **Error**: `BatchGetCalculatedAttributeForProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCalculatedAttributesBatchGetForProfilesRequest` | `amazon_connect/models/domains_calculated_attributes_batch_get_for_profiles_request.py` |
| `DomainsCalculatedAttributesBatchGetForProfilesRequestDict` | `amazon_connect/models/domains_calculated_attributes_batch_get_for_profiles_request.py` |
| `BatchGetCalculatedAttributeForProfileResponse` | `amazon_connect/models/batch_get_calculated_attribute_for_profile_response.py` |
| `BatchGetCalculatedAttributeForProfileErrorBody` | `amazon_connect/errors/batch_get_calculated_attribute_for_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.batch_get_case_rule

- **Route**: `POST /domains/{domainId}/rules-batch`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def batch_get_case_rule(domain_id: str, *, body: DomainsRulesBatchRequest | DomainsRulesBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `BatchGetCaseRuleResponse`
- **Returns (raw)**: `ApiResult[BatchGetCaseRuleResponse, BatchGetCaseRuleErrorBody]`
- **Error**: `BatchGetCaseRuleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRulesBatchRequest` | `amazon_connect/models/domains_rules_batch_request.py` |
| `DomainsRulesBatchRequestDict` | `amazon_connect/models/domains_rules_batch_request.py` |
| `BatchGetCaseRuleResponse` | `amazon_connect/models/batch_get_case_rule_response.py` |
| `BatchGetCaseRuleErrorBody` | `amazon_connect/errors/batch_get_case_rule_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.batch_get_field

- **Route**: `POST /domains/{domainId}/fields-batch`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def batch_get_field(domain_id: str, *, body: DomainsFieldsBatchRequest | DomainsFieldsBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `BatchGetFieldResponse`
- **Returns (raw)**: `ApiResult[BatchGetFieldResponse, BatchGetFieldErrorBody]`
- **Error**: `BatchGetFieldErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsFieldsBatchRequest` | `amazon_connect/models/domains_fields_batch_request.py` |
| `DomainsFieldsBatchRequestDict` | `amazon_connect/models/domains_fields_batch_request.py` |
| `BatchGetFieldResponse` | `amazon_connect/models/batch_get_field_response.py` |
| `BatchGetFieldErrorBody` | `amazon_connect/errors/batch_get_field_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.batch_get_flow_association

- **Route**: `POST /flow-associations-batch/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_flow_association(instance_id: str, *, body: FlowAssociationsBatchRequest | FlowAssociationsBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `BatchGetFlowAssociationResponse`
- **Returns (raw)**: `ApiResult[BatchGetFlowAssociationResponse, BatchGetFlowAssociationErrorBody]`
- **Error**: `BatchGetFlowAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowAssociationsBatchRequest` | `amazon_connect/models/flow_associations_batch_request.py` |
| `FlowAssociationsBatchRequestDict` | `amazon_connect/models/flow_associations_batch_request.py` |
| `BatchGetFlowAssociationResponse` | `amazon_connect/models/batch_get_flow_association_response.py` |
| `BatchGetFlowAssociationErrorBody` | `amazon_connect/errors/batch_get_flow_association_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.batch_get_profile

- **Route**: `POST /domains/{DomainName}/batch-get-profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def batch_get_profile(domain_name: str, *, body: DomainsBatchGetProfilesRequest | DomainsBatchGetProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `BatchGetProfileResponse`
- **Returns (raw)**: `ApiResult[BatchGetProfileResponse, BatchGetProfileErrorBody]`
- **Error**: `BatchGetProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsBatchGetProfilesRequest` | `amazon_connect/models/domains_batch_get_profiles_request.py` |
| `DomainsBatchGetProfilesRequestDict` | `amazon_connect/models/domains_batch_get_profiles_request.py` |
| `BatchGetProfileResponse` | `amazon_connect/models/batch_get_profile_response.py` |
| `BatchGetProfileErrorBody` | `amazon_connect/errors/batch_get_profile_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.batch_put_field_options

- **Route**: `PUT /domains/{domainId}/fields/{fieldId}/options`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def batch_put_field_options(domain_id: str, field_id: str, *, body: DomainsFieldsOptionsRequest | DomainsFieldsOptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `field_id`
- **Params**: `domain_id` — path `domainId` · `field_id` — path `fieldId` · `body` — JSON body
- **Returns (parsed)**: `BatchPutFieldOptionsResponse`
- **Returns (raw)**: `ApiResult[BatchPutFieldOptionsResponse, BatchPutFieldOptionsErrorBody]`
- **Error**: `BatchPutFieldOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsFieldsOptionsRequest` | `amazon_connect/models/domains_fields_options_request.py` |
| `DomainsFieldsOptionsRequestDict` | `amazon_connect/models/domains_fields_options_request.py` |
| `BatchPutFieldOptionsResponse` | `amazon_connect/models/batch_put_field_options_response.py` |
| `BatchPutFieldOptionsErrorBody` | `amazon_connect/errors/batch_put_field_options_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.batch_update_case

- **Route**: `PUT /cases:batchUpdateCase`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def batch_update_case(*, body: CasesBatchUpdateCaseRequest | CasesBatchUpdateCaseRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchUpdateCaseResponse`
- **Returns (raw)**: `ApiResult[BatchUpdateCaseResponse, BatchUpdateCaseErrorBody]`
- **Error**: `BatchUpdateCaseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CasesBatchUpdateCaseRequest` | `amazon_connect/models/cases_batch_update_case_request.py` |
| `CasesBatchUpdateCaseRequestDict` | `amazon_connect/models/cases_batch_update_case_request.py` |
| `BatchUpdateCaseResponse` | `amazon_connect/models/batch_update_case_response.py` |
| `BatchUpdateCaseErrorBody` | `amazon_connect/errors/batch_update_case_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.create_attached_file

- **Route**: `PUT /attached-files/{InstanceId}/files`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_attached_file(instance_id: str, associated_resource_arn: str, *, body: AttachedFilesFilesRequest | AttachedFilesFilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `associated_resource_arn`
- **Params**: `instance_id` — path `InstanceId` · `associated_resource_arn` — query `associatedResourceArn` · `body` — JSON body
- **Returns (parsed)**: `CreateAttachedFileResponse`
- **Returns (raw)**: `ApiResult[CreateAttachedFileResponse, CreateAttachedFileErrorBody]`
- **Error**: `CreateAttachedFileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachedFilesFilesRequest` | `amazon_connect/models/attached_files_files_request.py` |
| `AttachedFilesFilesRequestDict` | `amazon_connect/models/attached_files_files_request.py` |
| `CreateAttachedFileResponse` | `amazon_connect/models/create_attached_file_response.py` |
| `CreateAttachedFileErrorBody` | `amazon_connect/errors/create_attached_file_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.create_auth_code

- **Route**: `POST /auth/code/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_auth_code(instance_id: str, *, body: AuthCodeRequest | AuthCodeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateAuthCodeResponse`
- **Returns (raw)**: `ApiResult[CreateAuthCodeResponse, CreateAuthCodeErrorBody]`
- **Error**: `CreateAuthCodeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthCodeRequest` | `amazon_connect/models/auth_code_request.py` |
| `AuthCodeRequestDict` | `amazon_connect/models/auth_code_request.py` |
| `CreateAuthCodeResponse` | `amazon_connect/models/create_auth_code_response.py` |
| `CreateAuthCodeErrorBody` | `amazon_connect/errors/create_auth_code_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.create_push_notification_registration

- **Route**: `PUT /push-notification/{InstanceId}/registrations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_push_notification_registration(instance_id: str, *, body: PushNotificationRegistrationsRequest | PushNotificationRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreatePushNotificationRegistrationResponse`
- **Returns (raw)**: `ApiResult[CreatePushNotificationRegistrationResponse, CreatePushNotificationRegistrationErrorBody]`
- **Error**: `CreatePushNotificationRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PushNotificationRegistrationsRequest` | `amazon_connect/models/push_notification_registrations_request.py` |
| `PushNotificationRegistrationsRequestDict` | `amazon_connect/models/push_notification_registrations_request.py` |
| `CreatePushNotificationRegistrationResponse` | `amazon_connect/models/create_push_notification_registration_response.py` |
| `CreatePushNotificationRegistrationErrorBody` | `amazon_connect/errors/create_push_notification_registration_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.create_segment_estimate

- **Route**: `POST /domains/{DomainName}/segment-estimates`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_segment_estimate(domain_name: str, *, body: DomainsSegmentEstimatesRequest | DomainsSegmentEstimatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `CreateSegmentEstimateResponse`
- **Returns (raw)**: `ApiResult[CreateSegmentEstimateResponse, CreateSegmentEstimateErrorBody]`
- **Error**: `CreateSegmentEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsSegmentEstimatesRequest` | `amazon_connect/models/domains_segment_estimates_request.py` |
| `DomainsSegmentEstimatesRequestDict` | `amazon_connect/models/domains_segment_estimates_request.py` |
| `CreateSegmentEstimateResponse` | `amazon_connect/models/create_segment_estimate_response.py` |
| `CreateSegmentEstimateErrorBody` | `amazon_connect/errors/create_segment_estimate_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.create_segment_snapshot

- **Route**: `POST /domains/{DomainName}/segments/{SegmentDefinitionName}/snapshots`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_segment_snapshot(domain_name: str, segment_definition_name: str, *, body: DomainsSegmentsSnapshotsRequest | DomainsSegmentsSnapshotsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName` · `body` — JSON body
- **Returns (parsed)**: `CreateSegmentSnapshotResponse`
- **Returns (raw)**: `ApiResult[CreateSegmentSnapshotResponse, CreateSegmentSnapshotErrorBody]`
- **Error**: `CreateSegmentSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsSegmentsSnapshotsRequest` | `amazon_connect/models/domains_segments_snapshots_request.py` |
| `DomainsSegmentsSnapshotsRequestDict` | `amazon_connect/models/domains_segments_snapshots_request.py` |
| `CreateSegmentSnapshotResponse` | `amazon_connect/models/create_segment_snapshot_response.py` |
| `CreateSegmentSnapshotErrorBody` | `amazon_connect/errors/create_segment_snapshot_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.create_vocabulary

- **Route**: `POST /vocabulary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_vocabulary(instance_id: str, *, body: VocabularyRequest | VocabularyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `CreateVocabularyResponse`
- **Returns (raw)**: `ApiResult[CreateVocabularyResponse, CreateVocabularyErrorBody]`
- **Error**: `CreateVocabularyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VocabularyRequest` | `amazon_connect/models/vocabulary_request.py` |
| `VocabularyRequestDict` | `amazon_connect/models/vocabulary_request.py` |
| `CreateVocabularyResponse` | `amazon_connect/models/create_vocabulary_response.py` |
| `CreateVocabularyErrorBody` | `amazon_connect/errors/create_vocabulary_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.deactivate_evaluation_form

- **Route**: `POST /evaluation-forms/{InstanceId}/{EvaluationFormId}/deactivate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deactivate_evaluation_form(instance_id: str, evaluation_form_id: str, *, body: EvaluationFormsDeactivateRequest | EvaluationFormsDeactivateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `body` — JSON body
- **Returns (parsed)**: `DeactivateEvaluationFormResponse`
- **Returns (raw)**: `ApiResult[DeactivateEvaluationFormResponse, DeactivateEvaluationFormErrorBody]`
- **Error**: `DeactivateEvaluationFormErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationFormsDeactivateRequest` | `amazon_connect/models/evaluation_forms_deactivate_request.py` |
| `EvaluationFormsDeactivateRequestDict` | `amazon_connect/models/evaluation_forms_deactivate_request.py` |
| `DeactivateEvaluationFormResponse` | `amazon_connect/models/deactivate_evaluation_form_response.py` |
| `DeactivateEvaluationFormErrorBody` | `amazon_connect/errors/deactivate_evaluation_form_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.delete_campaign_channel_subtype_config

- **Route**: `DELETE /v2/campaigns/{id}/channel-subtype-config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_campaign_channel_subtype_config(id_: str, channel_subtype: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `channel_subtype`
- **Params**: `id_` — path `id` · `channel_subtype` — query `channelSubtype`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCampaignChannelSubtypeConfigErrorBody]`
- **Error**: `DeleteCampaignChannelSubtypeConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCampaignChannelSubtypeConfigErrorBody` | `amazon_connect/errors/delete_campaign_channel_subtype_config_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.delete_campaign_communication_time

- **Route**: `DELETE /v2/campaigns/{id}/communication-time`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_campaign_communication_time(id_: str, config: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `config`
- **Params**: `id_` — path `id` · `config` — query
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCampaignCommunicationTimeErrorBody]`
- **Error**: `DeleteCampaignCommunicationTimeErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCampaignCommunicationTimeErrorBody` | `amazon_connect/errors/delete_campaign_communication_time_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.delete_campaign_entry_limits

- **Route**: `DELETE /v2/campaigns/{id}/entry-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def delete_campaign_entry_limits(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCampaignEntryLimitsErrorBody]`
- **Error**: `DeleteCampaignEntryLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCampaignEntryLimitsErrorBody` | `amazon_connect/errors/delete_campaign_entry_limits_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.delete_push_notification_registration

- **Route**: `DELETE /push-notification/{InstanceId}/registrations/{RegistrationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_push_notification_registration(instance_id: str, registration_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `registration_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `registration_id` — path `RegistrationId` · `contact_id` — query `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePushNotificationRegistrationErrorBody]`
- **Error**: `DeletePushNotificationRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePushNotificationRegistrationErrorBody` | `amazon_connect/errors/delete_push_notification_registration_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.delete_session

- **Route**: `DELETE /auth/sessions/{InstanceId}/{SessionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_session(instance_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `session_id`
- **Params**: `instance_id` — path `InstanceId` · `session_id` — path `SessionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSessionErrorBody]`
- **Error**: `DeleteSessionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSessionErrorBody` | `amazon_connect/errors/delete_session_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.delete_vocabulary

- **Route**: `POST /vocabulary-remove/{InstanceId}/{VocabularyId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_vocabulary(instance_id: str, vocabulary_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `vocabulary_id`
- **Params**: `instance_id` — path `InstanceId` · `vocabulary_id` — path `VocabularyId`
- **Returns (parsed)**: `DeleteVocabularyResponse`
- **Returns (raw)**: `ApiResult[DeleteVocabularyResponse, DeleteVocabularyErrorBody]`
- **Error**: `DeleteVocabularyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceInUseExceptionAmazonConnectServiceOperationsApi` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVocabularyResponse` | `amazon_connect/models/delete_vocabulary_response.py` |
| `DeleteVocabularyErrorBody` | `amazon_connect/errors/delete_vocabulary_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseExceptionAmazonConnectServiceOperationsApi` | `amazon_connect/models/resource_in_use_exception_amazon_connect_service_operations_api.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.describe_authentication_profile

- **Route**: `GET /authentication-profiles/{InstanceId}/{AuthenticationProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_authentication_profile(authentication_profile_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authentication_profile_id`, `instance_id`
- **Params**: `authentication_profile_id` — path `AuthenticationProfileId` · `instance_id` — path `InstanceId`
- **Returns (parsed)**: `DescribeAuthenticationProfileResponse`
- **Returns (raw)**: `ApiResult[DescribeAuthenticationProfileResponse, DescribeAuthenticationProfileErrorBody]`
- **Error**: `DescribeAuthenticationProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuthenticationProfileResponse` | `amazon_connect/models/describe_authentication_profile_response.py` |
| `DescribeAuthenticationProfileErrorBody` | `amazon_connect/errors/describe_authentication_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.describe_user_hierarchy_structure

- **Route**: `GET /user-hierarchy-structure/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_user_hierarchy_structure(instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId`
- **Returns (parsed)**: `DescribeUserHierarchyStructureResponse`
- **Returns (raw)**: `ApiResult[DescribeUserHierarchyStructureResponse, DescribeUserHierarchyStructureErrorBody]`
- **Error**: `DescribeUserHierarchyStructureErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeUserHierarchyStructureResponse` | `amazon_connect/models/describe_user_hierarchy_structure_response.py` |
| `DescribeUserHierarchyStructureErrorBody` | `amazon_connect/errors/describe_user_hierarchy_structure_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.describe_vocabulary

- **Route**: `GET /vocabulary/{InstanceId}/{VocabularyId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vocabulary(instance_id: str, vocabulary_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `vocabulary_id`
- **Params**: `instance_id` — path `InstanceId` · `vocabulary_id` — path `VocabularyId`
- **Returns (parsed)**: `DescribeVocabularyResponse`
- **Returns (raw)**: `ApiResult[DescribeVocabularyResponse, DescribeVocabularyErrorBody]`
- **Error**: `DescribeVocabularyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeVocabularyResponse` | `amazon_connect/models/describe_vocabulary_response.py` |
| `DescribeVocabularyErrorBody` | `amazon_connect/errors/describe_vocabulary_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.detect_profile_object_type

- **Route**: `POST /domains/{DomainName}/detect/object-types`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def detect_profile_object_type(domain_name: str, *, body: DomainsDetectObjectTypesRequest | DomainsDetectObjectTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `DetectProfileObjectTypeResponse`
- **Returns (raw)**: `ApiResult[DetectProfileObjectTypeResponse, DetectProfileObjectTypeErrorBody]`
- **Error**: `DetectProfileObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsDetectObjectTypesRequest` | `amazon_connect/models/domains_detect_object_types_request.py` |
| `DomainsDetectObjectTypesRequestDict` | `amazon_connect/models/domains_detect_object_types_request.py` |
| `DetectProfileObjectTypeResponse` | `amazon_connect/models/detect_profile_object_type_response.py` |
| `DetectProfileObjectTypeErrorBody` | `amazon_connect/errors/detect_profile_object_type_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.disassociate_approved_origin

- **Route**: `DELETE /instance/{InstanceId}/approved-origin`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_approved_origin(instance_id: str, origin: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `origin`
- **Params**: `instance_id` — path `InstanceId` · `origin` — query · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateApprovedOriginErrorBody]`
- **Error**: `DisassociateApprovedOriginErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateApprovedOriginErrorBody` | `amazon_connect/errors/disassociate_approved_origin_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_bot

- **Route**: `POST /instance/{InstanceId}/bot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_bot(instance_id: str, *, body: InstanceBotRequest | InstanceBotRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateBotErrorBody]`
- **Error**: `DisassociateBotErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceBotRequest` | `amazon_connect/models/instance_bot_request.py` |
| `InstanceBotRequestDict` | `amazon_connect/models/instance_bot_request.py` |
| `DisassociateBotErrorBody` | `amazon_connect/errors/disassociate_bot_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_email_address_alias

- **Route**: `POST /email-addresses/{InstanceId}/{EmailAddressId}/disassociate-alias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_email_address_alias(email_address_id: str, instance_id: str, *, body: EmailAddressesDisassociateAliasRequest | EmailAddressesDisassociateAliasRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `email_address_id`, `instance_id`
- **Params**: `email_address_id` — path `EmailAddressId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateEmailAddressAliasErrorBody]`
- **Error**: `DisassociateEmailAddressAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EmailAddressesDisassociateAliasRequest` | `amazon_connect/models/email_addresses_disassociate_alias_request.py` |
| `EmailAddressesDisassociateAliasRequestDict` | `amazon_connect/models/email_addresses_disassociate_alias_request.py` |
| `DisassociateEmailAddressAliasErrorBody` | `amazon_connect/errors/disassociate_email_address_alias_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_hours_of_operations

- **Route**: `POST /hours-of-operations/{InstanceId}/{HoursOfOperationId}/disassociate-hours`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_hours_of_operations(instance_id: str, hours_of_operation_id: str, *, body: HoursOfOperationsDisassociateHoursRequest | HoursOfOperationsDisassociateHoursRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateHoursOfOperationsErrorBody]`
- **Error**: `DisassociateHoursOfOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HoursOfOperationsDisassociateHoursRequest` | `amazon_connect/models/hours_of_operations_disassociate_hours_request.py` |
| `HoursOfOperationsDisassociateHoursRequestDict` | `amazon_connect/models/hours_of_operations_disassociate_hours_request.py` |
| `DisassociateHoursOfOperationsErrorBody` | `amazon_connect/errors/disassociate_hours_of_operations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_lambda_function

- **Route**: `DELETE /instance/{InstanceId}/lambda-function`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_lambda_function(instance_id: str, function_arn: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `function_arn`
- **Params**: `instance_id` — path `InstanceId` · `function_arn` — query `functionArn` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateLambdaFunctionErrorBody]`
- **Error**: `DisassociateLambdaFunctionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateLambdaFunctionErrorBody` | `amazon_connect/errors/disassociate_lambda_function_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_lex_bot

- **Route**: `DELETE /instance/{InstanceId}/lex-bot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_lex_bot(instance_id: str, bot_name: str, lex_region: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `bot_name`, `lex_region`
- **Params**: `instance_id` — path `InstanceId` · `bot_name` — query `botName` · `lex_region` — query `lexRegion` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateLexBotErrorBody]`
- **Error**: `DisassociateLexBotErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateLexBotErrorBody` | `amazon_connect/errors/disassociate_lex_bot_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_queue_email_addresses

- **Route**: `POST /queues/{InstanceId}/{QueueId}/disassociate-email-addresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_queue_email_addresses(instance_id: str, queue_id: str, *, body: QueuesDisassociateEmailAddressesRequest | QueuesDisassociateEmailAddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateQueueEmailAddressesErrorBody]`
- **Error**: `DisassociateQueueEmailAddressesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesDisassociateEmailAddressesRequest` | `amazon_connect/models/queues_disassociate_email_addresses_request.py` |
| `QueuesDisassociateEmailAddressesRequestDict` | `amazon_connect/models/queues_disassociate_email_addresses_request.py` |
| `DisassociateQueueEmailAddressesErrorBody` | `amazon_connect/errors/disassociate_queue_email_addresses_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_queue_quick_connects

- **Route**: `POST /queues/{InstanceId}/{QueueId}/disassociate-quick-connects`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_queue_quick_connects(instance_id: str, queue_id: str, *, body: QueuesDisassociateQuickConnectsRequest | QueuesDisassociateQuickConnectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateQueueQuickConnectsErrorBody]`
- **Error**: `DisassociateQueueQuickConnectsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesDisassociateQuickConnectsRequest` | `amazon_connect/models/queues_disassociate_quick_connects_request.py` |
| `QueuesDisassociateQuickConnectsRequestDict` | `amazon_connect/models/queues_disassociate_quick_connects_request.py` |
| `DisassociateQueueQuickConnectsErrorBody` | `amazon_connect/errors/disassociate_queue_quick_connects_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_routing_profile_queues

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/disassociate-queues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_routing_profile_queues(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesDisassociateQueuesRequest | RoutingProfilesDisassociateQueuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateRoutingProfileQueuesErrorBody]`
- **Error**: `DisassociateRoutingProfileQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesDisassociateQueuesRequest` | `amazon_connect/models/routing_profiles_disassociate_queues_request.py` |
| `RoutingProfilesDisassociateQueuesRequestDict` | `amazon_connect/models/routing_profiles_disassociate_queues_request.py` |
| `DisassociateRoutingProfileQueuesErrorBody` | `amazon_connect/errors/disassociate_routing_profile_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_security_key

- **Route**: `DELETE /instance/{InstanceId}/security-key/{AssociationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_security_key(instance_id: str, association_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `association_id`
- **Params**: `instance_id` — path `InstanceId` · `association_id` — path `AssociationId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateSecurityKeyErrorBody]`
- **Error**: `DisassociateSecurityKeyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateSecurityKeyErrorBody` | `amazon_connect/errors/disassociate_security_key_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_security_profiles

- **Route**: `POST /disassociate-security-profiles/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_security_profiles(instance_id: str, *, body: DisassociateSecurityProfilesRequest | DisassociateSecurityProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateSecurityProfilesErrorBody]`
- **Error**: `DisassociateSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateSecurityProfilesRequest` | `amazon_connect/models/disassociate_security_profiles_request.py` |
| `DisassociateSecurityProfilesRequestDict` | `amazon_connect/models/disassociate_security_profiles_request.py` |
| `DisassociateSecurityProfilesErrorBody` | `amazon_connect/errors/disassociate_security_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_user_proficiencies

- **Route**: `POST /users/{InstanceId}/{UserId}/disassociate-proficiencies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_user_proficiencies(instance_id: str, user_id: str, *, body: UsersDisassociateProficienciesRequest | UsersDisassociateProficienciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `user_id` — path `UserId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisassociateUserProficienciesErrorBody]`
- **Error**: `DisassociateUserProficienciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDisassociateProficienciesRequest` | `amazon_connect/models/users_disassociate_proficiencies_request.py` |
| `UsersDisassociateProficienciesRequestDict` | `amazon_connect/models/users_disassociate_proficiencies_request.py` |
| `DisassociateUserProficienciesErrorBody` | `amazon_connect/errors/disassociate_user_proficiencies_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.disassociate_workspace

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/disassociate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_workspace(instance_id: str, workspace_id: str, *, body: WorkspacesDisassociateRequest | WorkspacesDisassociateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `DisassociateWorkspaceResponse`
- **Returns (raw)**: `ApiResult[DisassociateWorkspaceResponse, DisassociateWorkspaceErrorBody]`
- **Error**: `DisassociateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesDisassociateRequest` | `amazon_connect/models/workspaces_disassociate_request.py` |
| `WorkspacesDisassociateRequestDict` | `amazon_connect/models/workspaces_disassociate_request.py` |
| `DisassociateWorkspaceResponse` | `amazon_connect/models/disassociate_workspace_response.py` |
| `DisassociateWorkspaceErrorBody` | `amazon_connect/errors/disassociate_workspace_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.evaluate_session

- **Route**: `POST /#EvaluateSession`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def evaluate_session(x_amz_target: XAmzTargetAmazonConnectServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EvaluateSessionErrorBody]`
- **Error**: `EvaluateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonConnectServiceOperationsApiOrStr` | `amazon_connect/models/enums/x_amz_target_amazon_connect_service_operations_api.py` |
| `EvaluateSessionErrorBody` | `amazon_connect/errors/evaluate_session_error.py` |

### client.operations.get_campaign_state

- **Route**: `GET /campaigns/{id}/state`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_campaign_state(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetCampaignStateResponse`
- **Returns (raw)**: `ApiResult[GetCampaignStateResponse, GetCampaignStateErrorBody]`
- **Error**: `GetCampaignStateErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCampaignStateResponse` | `amazon_connect/models/get_campaign_state_response.py` |
| `GetCampaignStateErrorBody` | `amazon_connect/errors/get_campaign_state_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.get_campaign_state1

- **Route**: `GET /v2/campaigns/{id}/state`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_campaign_state1(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `GetCampaignStateResponse`
- **Returns (raw)**: `ApiResult[GetCampaignStateResponse, GetCampaignState1ErrorBody]`
- **Error**: `GetCampaignState1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCampaignStateResponse` | `amazon_connect/models/get_campaign_state_response.py` |
| `GetCampaignState1ErrorBody` | `amazon_connect/errors/get_campaign_state1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.get_campaign_state_batch

- **Route**: `POST /campaigns-state`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_campaign_state_batch(*, body: CampaignsStateRequest | CampaignsStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCampaignStateBatchResponse`
- **Returns (raw)**: `ApiResult[GetCampaignStateBatchResponse, GetCampaignStateBatchErrorBody]`
- **Error**: `GetCampaignStateBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsStateRequest` | `amazon_connect/models/campaigns_state_request.py` |
| `CampaignsStateRequestDict` | `amazon_connect/models/campaigns_state_request.py` |
| `GetCampaignStateBatchResponse` | `amazon_connect/models/get_campaign_state_batch_response.py` |
| `GetCampaignStateBatchErrorBody` | `amazon_connect/errors/get_campaign_state_batch_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.get_campaign_state_batch1

- **Route**: `POST /v2/campaigns-state`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def get_campaign_state_batch1(*, body: V2CampaignsStateRequest | V2CampaignsStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCampaignStateBatchResponse`
- **Returns (raw)**: `ApiResult[GetCampaignStateBatchResponse, GetCampaignStateBatch1ErrorBody]`
- **Error**: `GetCampaignStateBatch1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsStateRequest` | `amazon_connect/models/v2_campaigns_state_request.py` |
| `V2CampaignsStateRequestDict` | `amazon_connect/models/v2_campaigns_state_request.py` |
| `GetCampaignStateBatchResponse` | `amazon_connect/models/get_campaign_state_batch_response.py` |
| `GetCampaignStateBatch1ErrorBody` | `amazon_connect/errors/get_campaign_state_batch1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.get_case_audit_events

- **Route**: `POST /domains/{domainId}/cases/{caseId}/audit-history`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_case_audit_events(case_id: str, domain_id: str, *, body: DomainsCasesAuditHistoryRequest | DomainsCasesAuditHistoryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `case_id`, `domain_id`
- **Params**: `case_id` — path `caseId` · `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `GetCaseAuditEventsResponse`
- **Returns (raw)**: `ApiResult[GetCaseAuditEventsResponse, GetCaseAuditEventsErrorBody]`
- **Error**: `GetCaseAuditEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesAuditHistoryRequest` | `amazon_connect/models/domains_cases_audit_history_request.py` |
| `DomainsCasesAuditHistoryRequestDict` | `amazon_connect/models/domains_cases_audit_history_request.py` |
| `GetCaseAuditEventsResponse` | `amazon_connect/models/get_case_audit_events_response.py` |
| `GetCaseAuditEventsErrorBody` | `amazon_connect/errors/get_case_audit_events_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.get_case_event_configuration

- **Route**: `POST /domains/{domainId}/case-event-configuration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_case_event_configuration(domain_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId`
- **Returns (parsed)**: `GetCaseEventConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetCaseEventConfigurationResponse, GetCaseEventConfigurationErrorBody]`
- **Error**: `GetCaseEventConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCaseEventConfigurationResponse` | `amazon_connect/models/get_case_event_configuration_response.py` |
| `GetCaseEventConfigurationErrorBody` | `amazon_connect/errors/get_case_event_configuration_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.get_cross_region_routing

- **Route**: `GET /cross-region-routing/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cross_region_routing(instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId`
- **Returns (parsed)**: `GetCrossRegionRoutingResponse`
- **Returns (raw)**: `ApiResult[GetCrossRegionRoutingResponse, GetCrossRegionRoutingErrorBody]`
- **Error**: `GetCrossRegionRoutingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCrossRegionRoutingResponse` | `amazon_connect/models/get_cross_region_routing_response.py` |
| `GetCrossRegionRoutingErrorBody` | `amazon_connect/errors/get_cross_region_routing_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.get_effective_hours_of_operations

- **Route**: `GET /effective-hours-of-operations/{InstanceId}/{HoursOfOperationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_effective_hours_of_operations(instance_id: str, hours_of_operation_id: str, from_date: str, to_date: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`, `from_date`, `to_date`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `from_date` — query `fromDate` · `to_date` — query `toDate`
- **Returns (parsed)**: `GetEffectiveHoursOfOperationsResponse`
- **Returns (raw)**: `ApiResult[GetEffectiveHoursOfOperationsResponse, GetEffectiveHoursOfOperationsErrorBody]`
- **Error**: `GetEffectiveHoursOfOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEffectiveHoursOfOperationsResponse` | `amazon_connect/models/get_effective_hours_of_operations_response.py` |
| `GetEffectiveHoursOfOperationsErrorBody` | `amazon_connect/errors/get_effective_hours_of_operations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.get_evaluation_form_validation

- **Route**: `GET /evaluation-forms/{InstanceId}/{EvaluationFormId}/validation-results`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_evaluation_form_validation(instance_id: str, evaluation_form_id: str, *, version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `version` — query
- **Returns (parsed)**: `GetEvaluationFormValidationResponse`
- **Returns (raw)**: `ApiResult[GetEvaluationFormValidationResponse, GetEvaluationFormValidationErrorBody]`
- **Error**: `GetEvaluationFormValidationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEvaluationFormValidationResponse` | `amazon_connect/models/get_evaluation_form_validation_response.py` |
| `GetEvaluationFormValidationErrorBody` | `amazon_connect/errors/get_evaluation_form_validation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.get_matches

- **Route**: `GET /domains/{DomainName}/matches`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_matches(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `GetMatchesResponse`
- **Returns (raw)**: `ApiResult[GetMatchesResponse, GetMatchesErrorBody]`
- **Error**: `GetMatchesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMatchesResponse` | `amazon_connect/models/get_matches_response.py` |
| `GetMatchesErrorBody` | `amazon_connect/errors/get_matches_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_merge_cases_status

- **Route**: `POST /domains/{domainId}/cases/{caseId}/merge-status`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def get_merge_cases_status(domain_id: str, case_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId`
- **Returns (parsed)**: `GetMergeCasesStatusResponse`
- **Returns (raw)**: `ApiResult[GetMergeCasesStatusResponse, GetMergeCasesStatusErrorBody]`
- **Error**: `GetMergeCasesStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMergeCasesStatusResponse` | `amazon_connect/models/get_merge_cases_status_response.py` |
| `GetMergeCasesStatusErrorBody` | `amazon_connect/errors/get_merge_cases_status_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.get_object_type_attribute_statistics

- **Route**: `POST /domains/{DomainName}/object-types/{ObjectTypeName}/attributes/{AttributeName}/statistics`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_object_type_attribute_statistics(domain_name: str, object_type_name: str, attribute_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `object_type_name`, `attribute_name`
- **Params**: `domain_name` — path `DomainName` · `object_type_name` — path `ObjectTypeName` · `attribute_name` — path `AttributeName`
- **Returns (parsed)**: `GetObjectTypeAttributeStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetObjectTypeAttributeStatisticsResponse, GetObjectTypeAttributeStatisticsErrorBody]`
- **Error**: `GetObjectTypeAttributeStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetObjectTypeAttributeStatisticsResponse` | `amazon_connect/models/get_object_type_attribute_statistics_response.py` |
| `GetObjectTypeAttributeStatisticsErrorBody` | `amazon_connect/errors/get_object_type_attribute_statistics_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_profile_history_record

- **Route**: `GET /domains/{DomainName}/profiles/{ProfileId}/history-records/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_profile_history_record(domain_name: str, profile_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `profile_id`, `id_`
- **Params**: `domain_name` — path `DomainName` · `profile_id` — path `ProfileId` · `id_` — path `Id`
- **Returns (parsed)**: `GetProfileHistoryRecordResponse`
- **Returns (raw)**: `ApiResult[GetProfileHistoryRecordResponse, GetProfileHistoryRecordErrorBody]`
- **Error**: `GetProfileHistoryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetProfileHistoryRecordResponse` | `amazon_connect/models/get_profile_history_record_response.py` |
| `GetProfileHistoryRecordErrorBody` | `amazon_connect/errors/get_profile_history_record_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_profile_recommendations

- **Route**: `POST /domains/{DomainName}/profiles/{ProfileId}/recommendations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_profile_recommendations(domain_name: str, profile_id: str, *, body: DomainsProfilesRecommendationsRequest | DomainsProfilesRecommendationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `profile_id`
- **Params**: `domain_name` — path `DomainName` · `profile_id` — path `ProfileId` · `body` — JSON body
- **Returns (parsed)**: `GetProfileRecommendationsResponse`
- **Returns (raw)**: `ApiResult[GetProfileRecommendationsResponse, GetProfileRecommendationsErrorBody]`
- **Error**: `GetProfileRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsProfilesRecommendationsRequest` | `amazon_connect/models/domains_profiles_recommendations_request.py` |
| `DomainsProfilesRecommendationsRequestDict` | `amazon_connect/models/domains_profiles_recommendations_request.py` |
| `GetProfileRecommendationsResponse` | `amazon_connect/models/get_profile_recommendations_response.py` |
| `GetProfileRecommendationsErrorBody` | `amazon_connect/errors/get_profile_recommendations_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_prompt_file

- **Route**: `GET /prompts/{InstanceId}/{PromptId}/file`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_prompt_file(instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `prompt_id`
- **Params**: `instance_id` — path `InstanceId` · `prompt_id` — path `PromptId`
- **Returns (parsed)**: `GetPromptFileResponse`
- **Returns (raw)**: `ApiResult[GetPromptFileResponse, GetPromptFileErrorBody]`
- **Error**: `GetPromptFileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPromptFileResponse` | `amazon_connect/models/get_prompt_file_response.py` |
| `GetPromptFileErrorBody` | `amazon_connect/errors/get_prompt_file_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.get_segment_estimate

- **Route**: `GET /domains/{DomainName}/segment-estimates/{EstimateId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_segment_estimate(domain_name: str, estimate_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `estimate_id`
- **Params**: `domain_name` — path `DomainName` · `estimate_id` — path `EstimateId`
- **Returns (parsed)**: `GetSegmentEstimateResponse`
- **Returns (raw)**: `ApiResult[GetSegmentEstimateResponse, GetSegmentEstimateErrorBody]`
- **Error**: `GetSegmentEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSegmentEstimateResponse` | `amazon_connect/models/get_segment_estimate_response.py` |
| `GetSegmentEstimateErrorBody` | `amazon_connect/errors/get_segment_estimate_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_segment_membership

- **Route**: `POST /domains/{DomainName}/segments/{SegmentDefinitionName}/membership`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_segment_membership(domain_name: str, segment_definition_name: str, *, body: DomainsSegmentsMembershipRequest | DomainsSegmentsMembershipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName` · `body` — JSON body
- **Returns (parsed)**: `GetSegmentMembershipResponse`
- **Returns (raw)**: `ApiResult[GetSegmentMembershipResponse, GetSegmentMembershipErrorBody]`
- **Error**: `GetSegmentMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsSegmentsMembershipRequest` | `amazon_connect/models/domains_segments_membership_request.py` |
| `DomainsSegmentsMembershipRequestDict` | `amazon_connect/models/domains_segments_membership_request.py` |
| `GetSegmentMembershipResponse` | `amazon_connect/models/get_segment_membership_response.py` |
| `GetSegmentMembershipErrorBody` | `amazon_connect/errors/get_segment_membership_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_segment_snapshot

- **Route**: `GET /domains/{DomainName}/segments/{SegmentDefinitionName}/snapshots/{SnapshotId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_segment_snapshot(domain_name: str, segment_definition_name: str, snapshot_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`, `snapshot_id`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName` · `snapshot_id` — path `SnapshotId`
- **Returns (parsed)**: `GetSegmentSnapshotResponse`
- **Returns (raw)**: `ApiResult[GetSegmentSnapshotResponse, GetSegmentSnapshotErrorBody]`
- **Error**: `GetSegmentSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSegmentSnapshotResponse` | `amazon_connect/models/get_segment_snapshot_response.py` |
| `GetSegmentSnapshotErrorBody` | `amazon_connect/errors/get_segment_snapshot_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_similar_profiles

- **Route**: `POST /domains/{DomainName}/matches`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_similar_profiles(domain_name: str, *, next_token: str | None = None, max_results: int | None = None, body: DomainsMatchesRequest | DomainsMatchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `next_token` — query `next-token` · `max_results` — query `max-results` · `body` — JSON body
- **Returns (parsed)**: `GetSimilarProfilesResponse`
- **Returns (raw)**: `ApiResult[GetSimilarProfilesResponse, GetSimilarProfilesErrorBody]`
- **Error**: `GetSimilarProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsMatchesRequest` | `amazon_connect/models/domains_matches_request.py` |
| `DomainsMatchesRequestDict` | `amazon_connect/models/domains_matches_request.py` |
| `GetSimilarProfilesResponse` | `amazon_connect/models/get_similar_profiles_response.py` |
| `GetSimilarProfilesErrorBody` | `amazon_connect/errors/get_similar_profiles_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_test_case_execution_summary

- **Route**: `GET /test-cases/{InstanceId}/{TestCaseId}/{TestCaseExecutionId}/summary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_test_case_execution_summary(instance_id: str, test_case_id: str, test_case_execution_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_id`, `test_case_execution_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — path `TestCaseId` · `test_case_execution_id` — path `TestCaseExecutionId`
- **Returns (parsed)**: `GetTestCaseExecutionSummaryResponse`
- **Returns (raw)**: `ApiResult[GetTestCaseExecutionSummaryResponse, GetTestCaseExecutionSummaryErrorBody]`
- **Error**: `GetTestCaseExecutionSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTestCaseExecutionSummaryResponse` | `amazon_connect/models/get_test_case_execution_summary_response.py` |
| `GetTestCaseExecutionSummaryErrorBody` | `amazon_connect/errors/get_test_case_execution_summary_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.get_traffic_distribution

- **Route**: `GET /traffic-distribution/{Id}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_traffic_distribution(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetTrafficDistributionResponse`
- **Returns (raw)**: `ApiResult[GetTrafficDistributionResponse, GetTrafficDistributionErrorBody]`
- **Error**: `GetTrafficDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTrafficDistributionResponse` | `amazon_connect/models/get_traffic_distribution_response.py` |
| `GetTrafficDistributionErrorBody` | `amazon_connect/errors/get_traffic_distribution_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.get_upload_job_path

- **Route**: `GET /domains/{DomainName}/upload-jobs/{JobId}/path`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_upload_job_path(domain_name: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `job_id`
- **Params**: `domain_name` — path `DomainName` · `job_id` — path `JobId`
- **Returns (parsed)**: `GetUploadJobPathResponse`
- **Returns (raw)**: `ApiResult[GetUploadJobPathResponse, GetUploadJobPathErrorBody]`
- **Error**: `GetUploadJobPathErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUploadJobPathResponse` | `amazon_connect/models/get_upload_job_path_response.py` |
| `GetUploadJobPathErrorBody` | `amazon_connect/errors/get_upload_job_path_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.get_workflow_steps

- **Route**: `GET /domains/{DomainName}/workflows/{WorkflowId}/steps`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_workflow_steps(domain_name: str, workflow_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `workflow_id`
- **Params**: `domain_name` — path `DomainName` · `workflow_id` — path `WorkflowId` · `next_token` — query `next-token` · `max_results` — query `max-results`
- **Returns (parsed)**: `GetWorkflowStepsResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowStepsResponse, GetWorkflowStepsErrorBody]`
- **Error**: `GetWorkflowStepsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowStepsResponse` | `amazon_connect/models/get_workflow_steps_response.py` |
| `GetWorkflowStepsErrorBody` | `amazon_connect/errors/get_workflow_steps_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.list_analytics_data_lake_data_sets

- **Route**: `GET /analytics-data/instance/{InstanceId}/datasets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_analytics_data_lake_data_sets(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAnalyticsDataLakeDataSetsResponse`
- **Returns (raw)**: `ApiResult[ListAnalyticsDataLakeDataSetsResponse, ListAnalyticsDataLakeDataSetsErrorBody]`
- **Error**: `ListAnalyticsDataLakeDataSetsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAnalyticsDataLakeDataSetsResponse` | `amazon_connect/models/list_analytics_data_lake_data_sets_response.py` |
| `ListAnalyticsDataLakeDataSetsErrorBody` | `amazon_connect/errors/list_analytics_data_lake_data_sets_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_approved_origins

- **Route**: `GET /instance/{InstanceId}/approved-origins`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_approved_origins(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListApprovedOriginsResponse`
- **Returns (raw)**: `ApiResult[ListApprovedOriginsResponse, ListApprovedOriginsErrorBody]`
- **Error**: `ListApprovedOriginsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApprovedOriginsResponse` | `amazon_connect/models/list_approved_origins_response.py` |
| `ListApprovedOriginsErrorBody` | `amazon_connect/errors/list_approved_origins_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_authentication_profiles

- **Route**: `GET /authentication-profiles-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_authentication_profiles(instance_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAuthenticationProfilesResponse`
- **Returns (raw)**: `ApiResult[ListAuthenticationProfilesResponse, ListAuthenticationProfilesErrorBody]`
- **Error**: `ListAuthenticationProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAuthenticationProfilesResponse` | `amazon_connect/models/list_authentication_profiles_response.py` |
| `ListAuthenticationProfilesErrorBody` | `amazon_connect/errors/list_authentication_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_bots

- **Route**: `GET /instance/{InstanceId}/bots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_bots(instance_id: str, lex_version: LexVersionOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `lex_version`
- **Params**: `instance_id` — path `InstanceId` · `lex_version` — query `lexVersion` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListBotsResponse`
- **Returns (raw)**: `ApiResult[ListBotsResponse, ListBotsErrorBody]`
- **Error**: `ListBotsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LexVersionOrStr` | `amazon_connect/models/enums/lex_version.py` |
| `ListBotsResponse` | `amazon_connect/models/list_bots_response.py` |
| `ListBotsErrorBody` | `amazon_connect/errors/list_bots_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_campaigns

- **Route**: `POST /campaigns-summary`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def list_campaigns(*, body: CampaignsSummaryRequest | CampaignsSummaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCampaignsResponse`
- **Returns (raw)**: `ApiResult[ListCampaignsResponse, ListCampaignsErrorBody]`
- **Error**: `ListCampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsSummaryRequest` | `amazon_connect/models/campaigns_summary_request.py` |
| `CampaignsSummaryRequestDict` | `amazon_connect/models/campaigns_summary_request.py` |
| `ListCampaignsResponse` | `amazon_connect/models/list_campaigns_response.py` |
| `ListCampaignsErrorBody` | `amazon_connect/errors/list_campaigns_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.list_campaigns1

- **Route**: `POST /v2/campaigns-summary`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def list_campaigns1(*, body: V2CampaignsSummaryRequest | V2CampaignsSummaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCampaignsResponse`
- **Returns (raw)**: `ApiResult[ListCampaignsResponse, ListCampaigns1ErrorBody]`
- **Error**: `ListCampaigns1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsSummaryRequest` | `amazon_connect/models/v2_campaigns_summary_request.py` |
| `V2CampaignsSummaryRequestDict` | `amazon_connect/models/v2_campaigns_summary_request.py` |
| `ListCampaignsResponse` | `amazon_connect/models/list_campaigns_response.py` |
| `ListCampaigns1ErrorBody` | `amazon_connect/errors/list_campaigns1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.list_case_rules

- **Route**: `POST /domains/{domainId}/rules-list/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_case_rules(domain_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListCaseRulesResponse`
- **Returns (raw)**: `ApiResult[ListCaseRulesResponse, ListCaseRulesErrorBody]`
- **Error**: `ListCaseRulesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCaseRulesResponse` | `amazon_connect/models/list_case_rules_response.py` |
| `ListCaseRulesErrorBody` | `amazon_connect/errors/list_case_rules_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.list_cases_for_contact

- **Route**: `POST /domains/{domainId}/list-cases-for-contact`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_cases_for_contact(domain_id: str, *, body: DomainsListCasesForContactRequest | DomainsListCasesForContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `ListCasesForContactResponse`
- **Returns (raw)**: `ApiResult[ListCasesForContactResponse, ListCasesForContactErrorBody]`
- **Error**: `ListCasesForContactErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsListCasesForContactRequest` | `amazon_connect/models/domains_list_cases_for_contact_request.py` |
| `DomainsListCasesForContactRequestDict` | `amazon_connect/models/domains_list_cases_for_contact_request.py` |
| `ListCasesForContactResponse` | `amazon_connect/models/list_cases_for_contact_response.py` |
| `ListCasesForContactErrorBody` | `amazon_connect/errors/list_cases_for_contact_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.list_child_hours_of_operations

- **Route**: `GET /hours-of-operations/{InstanceId}/{HoursOfOperationId}/hours`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_child_hours_of_operations(instance_id: str, hours_of_operation_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `hours_of_operation_id`
- **Params**: `instance_id` — path `InstanceId` · `hours_of_operation_id` — path `HoursOfOperationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListChildHoursOfOperationsResponse`
- **Returns (raw)**: `ApiResult[ListChildHoursOfOperationsResponse, ListChildHoursOfOperationsErrorBody]`
- **Error**: `ListChildHoursOfOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListChildHoursOfOperationsResponse` | `amazon_connect/models/list_child_hours_of_operations_response.py` |
| `ListChildHoursOfOperationsErrorBody` | `amazon_connect/errors/list_child_hours_of_operations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_contact_flow_aliases

- **Route**: `GET /contact-flows/{InstanceId}/{ContactFlowId}/aliases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_flow_aliases(instance_id: str, contact_flow_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_id` — path `ContactFlowId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListContactFlowAliasesResponse`
- **Returns (raw)**: `ApiResult[ListContactFlowAliasesResponse, ListContactFlowAliasesErrorBody]`
- **Error**: `ListContactFlowAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactFlowAliasesResponse` | `amazon_connect/models/list_contact_flow_aliases_response.py` |
| `ListContactFlowAliasesErrorBody` | `amazon_connect/errors/list_contact_flow_aliases_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_contact_flow_module_aliases

- **Route**: `GET /contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/aliases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_flow_module_aliases(instance_id: str, contact_flow_module_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_flow_module_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_flow_module_id` — path `ContactFlowModuleId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListContactFlowModuleAliasesResponse`
- **Returns (raw)**: `ApiResult[ListContactFlowModuleAliasesResponse, ListContactFlowModuleAliasesErrorBody]`
- **Error**: `ListContactFlowModuleAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListContactFlowModuleAliasesResponse` | `amazon_connect/models/list_contact_flow_module_aliases_response.py` |
| `ListContactFlowModuleAliasesErrorBody` | `amazon_connect/errors/list_contact_flow_module_aliases_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_contact_flow_modules

- **Route**: `GET /contact-flow-modules-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_flow_modules(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, state: StateListContactFlowModulesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `state` — query
- **Returns (parsed)**: `ListContactFlowModulesResponse`
- **Returns (raw)**: `ApiResult[ListContactFlowModulesResponse, ListContactFlowModulesErrorBody]`
- **Error**: `ListContactFlowModulesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StateListContactFlowModulesOrStr` | `amazon_connect/models/enums/state_list_contact_flow_modules.py` |
| `ListContactFlowModulesResponse` | `amazon_connect/models/list_contact_flow_modules_response.py` |
| `ListContactFlowModulesErrorBody` | `amazon_connect/errors/list_contact_flow_modules_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_default_vocabularies

- **Route**: `POST /default-vocabulary-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_default_vocabularies(instance_id: str, *, body: DefaultVocabularySummaryRequest | DefaultVocabularySummaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `ListDefaultVocabulariesResponse`
- **Returns (raw)**: `ApiResult[ListDefaultVocabulariesResponse, ListDefaultVocabulariesErrorBody]`
- **Error**: `ListDefaultVocabulariesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DefaultVocabularySummaryRequest` | `amazon_connect/models/default_vocabulary_summary_request.py` |
| `DefaultVocabularySummaryRequestDict` | `amazon_connect/models/default_vocabulary_summary_request.py` |
| `ListDefaultVocabulariesResponse` | `amazon_connect/models/list_default_vocabularies_response.py` |
| `ListDefaultVocabulariesErrorBody` | `amazon_connect/errors/list_default_vocabularies_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_entity_security_profiles

- **Route**: `POST /entity-security-profiles-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_entity_security_profiles(instance_id: str, *, body: EntitySecurityProfilesSummaryRequest | EntitySecurityProfilesSummaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `ListEntitySecurityProfilesResponse`
- **Returns (raw)**: `ApiResult[ListEntitySecurityProfilesResponse, ListEntitySecurityProfilesErrorBody]`
- **Error**: `ListEntitySecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntitySecurityProfilesSummaryRequest` | `amazon_connect/models/entity_security_profiles_summary_request.py` |
| `EntitySecurityProfilesSummaryRequestDict` | `amazon_connect/models/entity_security_profiles_summary_request.py` |
| `ListEntitySecurityProfilesResponse` | `amazon_connect/models/list_entity_security_profiles_response.py` |
| `ListEntitySecurityProfilesErrorBody` | `amazon_connect/errors/list_entity_security_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_evaluation_form_ai_versions

- **Route**: `GET /instances/{InstanceId}/evaluation-form-ai-versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_evaluation_form_ai_versions(instance_id: str, contact_interaction_type: ContactInteractionTypeListEvaluationFormAiVersionsOrStr, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_interaction_type`
- **Params**: `instance_id` — path `InstanceId` · `contact_interaction_type` — query `contactInteractionType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEvaluationFormAiVersionsResponse`
- **Returns (raw)**: `ApiResult[ListEvaluationFormAiVersionsResponse, ListEvaluationFormAiVersionsErrorBody]`
- **Error**: `ListEvaluationFormAiVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactInteractionTypeListEvaluationFormAiVersionsOrStr` | `amazon_connect/models/enums/contact_interaction_type_list_evaluation_form_ai_versions.py` |
| `ListEvaluationFormAiVersionsResponse` | `amazon_connect/models/list_evaluation_form_ai_versions_response.py` |
| `ListEvaluationFormAiVersionsErrorBody` | `amazon_connect/errors/list_evaluation_form_ai_versions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_field_options

- **Route**: `POST /domains/{domainId}/fields/{fieldId}/options-list`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_field_options(domain_id: str, field_id: str, *, max_results: int | None = None, next_token: str | None = None, values: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `field_id`
- **Params**: `domain_id` — path `domainId` · `field_id` — path `fieldId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `values` — query
- **Returns (parsed)**: `ListFieldOptionsResponse`
- **Returns (raw)**: `ApiResult[ListFieldOptionsResponse, ListFieldOptionsErrorBody]`
- **Error**: `ListFieldOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFieldOptionsResponse` | `amazon_connect/models/list_field_options_response.py` |
| `ListFieldOptionsErrorBody` | `amazon_connect/errors/list_field_options_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.list_fields

- **Route**: `POST /domains/{domainId}/fields-list`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_fields(domain_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFieldsResponse`
- **Returns (raw)**: `ApiResult[ListFieldsResponse, ListFieldsErrorBody]`
- **Error**: `ListFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFieldsResponse` | `amazon_connect/models/list_fields_response.py` |
| `ListFieldsErrorBody` | `amazon_connect/errors/list_fields_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.list_flow_associations

- **Route**: `GET /flow-associations-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_flow_associations(instance_id: str, *, resource_type: ResourceTypeListFlowAssociationsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `resource_type` — query `ResourceType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListFlowAssociationsResponse`
- **Returns (raw)**: `ApiResult[ListFlowAssociationsResponse, ListFlowAssociationsErrorBody]`
- **Error**: `ListFlowAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeListFlowAssociationsOrStr` | `amazon_connect/models/enums/resource_type_list_flow_associations.py` |
| `ListFlowAssociationsResponse` | `amazon_connect/models/list_flow_associations_response.py` |
| `ListFlowAssociationsErrorBody` | `amazon_connect/errors/list_flow_associations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_instance_storage_configs

- **Route**: `GET /instance/{InstanceId}/storage-configs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instance_storage_configs(instance_id: str, resource_type: ResourceTypeListInstanceStorageConfigsOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `resource_type` — query `resourceType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListInstanceStorageConfigsResponse`
- **Returns (raw)**: `ApiResult[ListInstanceStorageConfigsResponse, ListInstanceStorageConfigsErrorBody]`
- **Error**: `ListInstanceStorageConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeListInstanceStorageConfigsOrStr` | `amazon_connect/models/enums/resource_type_list_instance_storage_configs.py` |
| `ListInstanceStorageConfigsResponse` | `amazon_connect/models/list_instance_storage_configs_response.py` |
| `ListInstanceStorageConfigsErrorBody` | `amazon_connect/errors/list_instance_storage_configs_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_lambda_functions

- **Route**: `GET /instance/{InstanceId}/lambda-functions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_lambda_functions(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListLambdaFunctionsResponse`
- **Returns (raw)**: `ApiResult[ListLambdaFunctionsResponse, ListLambdaFunctionsErrorBody]`
- **Error**: `ListLambdaFunctionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLambdaFunctionsResponse` | `amazon_connect/models/list_lambda_functions_response.py` |
| `ListLambdaFunctionsErrorBody` | `amazon_connect/errors/list_lambda_functions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_layouts

- **Route**: `POST /domains/{domainId}/layouts-list`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_layouts(domain_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListLayoutsResponse`
- **Returns (raw)**: `ApiResult[ListLayoutsResponse, ListLayoutsErrorBody]`
- **Error**: `ListLayoutsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLayoutsResponse` | `amazon_connect/models/list_layouts_response.py` |
| `ListLayoutsErrorBody` | `amazon_connect/errors/list_layouts_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.list_lex_bots

- **Route**: `GET /instance/{InstanceId}/lex-bots`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_lex_bots(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListLexBotsResponse`
- **Returns (raw)**: `ApiResult[ListLexBotsResponse, ListLexBotsErrorBody]`
- **Error**: `ListLexBotsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLexBotsResponse` | `amazon_connect/models/list_lex_bots_response.py` |
| `ListLexBotsErrorBody` | `amazon_connect/errors/list_lex_bots_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_phone_numbers

- **Route**: `GET /phone-numbers-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_phone_numbers(instance_id: str, *, phone_number_types: list[PhoneNumberTypeListPhoneNumbersOrStr] | None = None, phone_number_country_codes: list[PhoneNumberCountryCodeListPhoneNumbersOrStr] | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `phone_number_types` — query `phoneNumberTypes` · `phone_number_country_codes` — query `phoneNumberCountryCodes` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPhoneNumbersResponse`
- **Returns (raw)**: `ApiResult[ListPhoneNumbersResponse, ListPhoneNumbersErrorBody]`
- **Error**: `ListPhoneNumbersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneNumberTypeListPhoneNumbersOrStr` | `amazon_connect/models/enums/phone_number_type_list_phone_numbers.py` |
| `PhoneNumberCountryCodeListPhoneNumbersOrStr` | `amazon_connect/models/enums/phone_number_country_code_list_phone_numbers.py` |
| `ListPhoneNumbersResponse` | `amazon_connect/models/list_phone_numbers_response.py` |
| `ListPhoneNumbersErrorBody` | `amazon_connect/errors/list_phone_numbers_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_prompts

- **Route**: `GET /prompts-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_prompts(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPromptsResponse`
- **Returns (raw)**: `ApiResult[ListPromptsResponse, ListPromptsErrorBody]`
- **Error**: `ListPromptsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPromptsResponse` | `amazon_connect/models/list_prompts_response.py` |
| `ListPromptsErrorBody` | `amazon_connect/errors/list_prompts_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_queues

- **Route**: `GET /queues-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_queues(instance_id: str, *, queue_types: list[QueueTypeListQueuesOrStr] | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_types` — query `queueTypes` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListQueuesResponse`
- **Returns (raw)**: `ApiResult[ListQueuesResponse, ListQueuesErrorBody]`
- **Error**: `ListQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueueTypeListQueuesOrStr` | `amazon_connect/models/enums/queue_type_list_queues.py` |
| `ListQueuesResponse` | `amazon_connect/models/list_queues_response.py` |
| `ListQueuesErrorBody` | `amazon_connect/errors/list_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_realtime_contact_analysis_segments

- **Route**: `POST /realtime-contact-analysis/analysis-segments`
- **Auth**: `sigv4`
- **Server**: `tertiary_amazon_connect_service_operations_api`
- **Signature**: `def list_realtime_contact_analysis_segments(*, body: RealtimeContactAnalysisAnalysisSegmentsRequest | RealtimeContactAnalysisAnalysisSegmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListRealtimeContactAnalysisSegmentsResponse`
- **Returns (raw)**: `ApiResult[ListRealtimeContactAnalysisSegmentsResponse, ListRealtimeContactAnalysisSegmentsErrorBody]`
- **Error**: `ListRealtimeContactAnalysisSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `ContactLensInvalidRequestException` [400] · `ContactLensAccessDeniedException` [403] · `ContactLensResourceNotFoundException` [404] · `ContactLensThrottlingException` [429] · `ContactLensInternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RealtimeContactAnalysisAnalysisSegmentsRequest` | `amazon_connect/models/realtime_contact_analysis_analysis_segments_request.py` |
| `RealtimeContactAnalysisAnalysisSegmentsRequestDict` | `amazon_connect/models/realtime_contact_analysis_analysis_segments_request.py` |
| `ListRealtimeContactAnalysisSegmentsResponse` | `amazon_connect/models/list_realtime_contact_analysis_segments_response.py` |
| `ListRealtimeContactAnalysisSegmentsErrorBody` | `amazon_connect/errors/list_realtime_contact_analysis_segments_error.py` |
| `ContactLensInvalidRequestException` | `amazon_connect/models/contact_lens_invalid_request_exception.py` |
| `ContactLensAccessDeniedException` | `amazon_connect/models/contact_lens_access_denied_exception.py` |
| `ContactLensResourceNotFoundException` | `amazon_connect/models/contact_lens_resource_not_found_exception.py` |
| `ContactLensThrottlingException` | `amazon_connect/models/contact_lens_throttling_exception.py` |
| `ContactLensInternalServiceException` | `amazon_connect/models/contact_lens_internal_service_exception.py` |

### client.operations.list_recommender_recipes

- **Route**: `GET /recommender-recipes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_recommender_recipes(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListRecommenderRecipesResponse`
- **Returns (raw)**: `ApiResult[ListRecommenderRecipesResponse, ListRecommenderRecipesErrorBody]`
- **Error**: `ListRecommenderRecipesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecommenderRecipesResponse` | `amazon_connect/models/list_recommender_recipes_response.py` |
| `ListRecommenderRecipesErrorBody` | `amazon_connect/errors/list_recommender_recipes_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.list_replication_findings

- **Route**: `GET /replication-findings/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_replication_findings(instance_id: str, resource_type: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `resource_type`
- **Params**: `instance_id` — path `InstanceId` · `resource_type` — query `resourceType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListReplicationFindingsResponse`
- **Returns (raw)**: `ApiResult[ListReplicationFindingsResponse, ListReplicationFindingsErrorBody]`
- **Error**: `ListReplicationFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListReplicationFindingsResponse` | `amazon_connect/models/list_replication_findings_response.py` |
| `ListReplicationFindingsErrorBody` | `amazon_connect/errors/list_replication_findings_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_routing_profile_manual_assignment_queues

- **Route**: `GET /routing-profiles/{InstanceId}/{RoutingProfileId}/manual-assignment-queues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_routing_profile_manual_assignment_queues(instance_id: str, routing_profile_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRoutingProfileManualAssignmentQueuesResponse`
- **Returns (raw)**: `ApiResult[ListRoutingProfileManualAssignmentQueuesResponse, ListRoutingProfileManualAssignmentQueuesErrorBody]`
- **Error**: `ListRoutingProfileManualAssignmentQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoutingProfileManualAssignmentQueuesResponse` | `amazon_connect/models/list_routing_profile_manual_assignment_queues_response.py` |
| `ListRoutingProfileManualAssignmentQueuesErrorBody` | `amazon_connect/errors/list_routing_profile_manual_assignment_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_routing_profiles

- **Route**: `GET /routing-profiles-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_routing_profiles(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRoutingProfilesResponse`
- **Returns (raw)**: `ApiResult[ListRoutingProfilesResponse, ListRoutingProfilesErrorBody]`
- **Error**: `ListRoutingProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoutingProfilesResponse` | `amazon_connect/models/list_routing_profiles_response.py` |
| `ListRoutingProfilesErrorBody` | `amazon_connect/errors/list_routing_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_security_keys

- **Route**: `GET /instance/{InstanceId}/security-keys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_keys(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityKeysResponse`
- **Returns (raw)**: `ApiResult[ListSecurityKeysResponse, ListSecurityKeysErrorBody]`
- **Error**: `ListSecurityKeysErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityKeysResponse` | `amazon_connect/models/list_security_keys_response.py` |
| `ListSecurityKeysErrorBody` | `amazon_connect/errors/list_security_keys_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_security_profile_ai_agents

- **Route**: `GET /security-profiles-ai-agents/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profile_ai_agents(security_profile_id: str, instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_id`, `instance_id`
- **Params**: `security_profile_id` — path `SecurityProfileId` · `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityProfileAiAgentsResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfileAiAgentsResponse, ListSecurityProfileAiAgentsErrorBody]`
- **Error**: `ListSecurityProfileAiAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfileAiAgentsResponse` | `amazon_connect/models/list_security_profile_ai_agents_response.py` |
| `ListSecurityProfileAiAgentsErrorBody` | `amazon_connect/errors/list_security_profile_ai_agents_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_security_profile_applications

- **Route**: `GET /security-profiles-applications/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profile_applications(security_profile_id: str, instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_id`, `instance_id`
- **Params**: `security_profile_id` — path `SecurityProfileId` · `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityProfileApplicationsResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfileApplicationsResponse, ListSecurityProfileApplicationsErrorBody]`
- **Error**: `ListSecurityProfileApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfileApplicationsResponse` | `amazon_connect/models/list_security_profile_applications_response.py` |
| `ListSecurityProfileApplicationsErrorBody` | `amazon_connect/errors/list_security_profile_applications_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_security_profile_flow_modules

- **Route**: `GET /security-profiles-flow-modules/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profile_flow_modules(security_profile_id: str, instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_id`, `instance_id`
- **Params**: `security_profile_id` — path `SecurityProfileId` · `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityProfileFlowModulesResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfileFlowModulesResponse, ListSecurityProfileFlowModulesErrorBody]`
- **Error**: `ListSecurityProfileFlowModulesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfileFlowModulesResponse` | `amazon_connect/models/list_security_profile_flow_modules_response.py` |
| `ListSecurityProfileFlowModulesErrorBody` | `amazon_connect/errors/list_security_profile_flow_modules_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_security_profile_permissions

- **Route**: `GET /security-profiles-permissions/{InstanceId}/{SecurityProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profile_permissions(security_profile_id: str, instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_id`, `instance_id`
- **Params**: `security_profile_id` — path `SecurityProfileId` · `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityProfilePermissionsResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfilePermissionsResponse, ListSecurityProfilePermissionsErrorBody]`
- **Error**: `ListSecurityProfilePermissionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfilePermissionsResponse` | `amazon_connect/models/list_security_profile_permissions_response.py` |
| `ListSecurityProfilePermissionsErrorBody` | `amazon_connect/errors/list_security_profile_permissions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_security_profiles

- **Route**: `GET /security-profiles-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profiles(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSecurityProfilesResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfilesResponse, ListSecurityProfilesErrorBody]`
- **Error**: `ListSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfilesResponse` | `amazon_connect/models/list_security_profiles_response.py` |
| `ListSecurityProfilesErrorBody` | `amazon_connect/errors/list_security_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_segment_subscription_events

- **Route**: `GET /domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscription-events`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_segment_subscription_events(domain_name: str, segment_definition_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`, `segment_definition_name`
- **Params**: `domain_name` — path `DomainName` · `segment_definition_name` — path `SegmentDefinitionName` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListSegmentSubscriptionEventsResponse`
- **Returns (raw)**: `ApiResult[ListSegmentSubscriptionEventsResponse, ListSegmentSubscriptionEventsErrorBody]`
- **Error**: `ListSegmentSubscriptionEventsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSegmentSubscriptionEventsResponse` | `amazon_connect/models/list_segment_subscription_events_response.py` |
| `ListSegmentSubscriptionEventsErrorBody` | `amazon_connect/errors/list_segment_subscription_events_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.list_templates

- **Route**: `POST /domains/{domainId}/templates-list`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def list_templates(domain_id: str, *, max_results: int | None = None, next_token: str | None = None, status: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `status` — query
- **Returns (parsed)**: `ListTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListTemplatesResponse, ListTemplatesErrorBody]`
- **Error**: `ListTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTemplatesResponse` | `amazon_connect/models/list_templates_response.py` |
| `ListTemplatesErrorBody` | `amazon_connect/errors/list_templates_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.list_test_case_execution_records

- **Route**: `GET /test-cases/{InstanceId}/{TestCaseId}/{TestCaseExecutionId}/records`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_test_case_execution_records(instance_id: str, test_case_id: str, test_case_execution_id: str, *, status: StatusInitiatedOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_id`, `test_case_execution_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — path `TestCaseId` · `test_case_execution_id` — path `TestCaseExecutionId` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListTestCaseExecutionRecordsResponse`
- **Returns (raw)**: `ApiResult[ListTestCaseExecutionRecordsResponse, ListTestCaseExecutionRecordsErrorBody]`
- **Error**: `ListTestCaseExecutionRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusInitiatedOrStr` | `amazon_connect/models/enums/status_initiated.py` |
| `ListTestCaseExecutionRecordsResponse` | `amazon_connect/models/list_test_case_execution_records_response.py` |
| `ListTestCaseExecutionRecordsErrorBody` | `amazon_connect/errors/list_test_case_execution_records_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_test_case_executions

- **Route**: `GET /test-case-executions/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_test_case_executions(instance_id: str, *, test_case_id: str | None = None, test_case_name: str | None = None, start_time: int | None = None, end_time: int | None = None, status: StatusInitiatedOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — query `testCaseId` · `test_case_name` — query `testCaseName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `status` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListTestCaseExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListTestCaseExecutionsResponse, ListTestCaseExecutionsErrorBody]`
- **Error**: `ListTestCaseExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusInitiatedOrStr` | `amazon_connect/models/enums/status_initiated.py` |
| `ListTestCaseExecutionsResponse` | `amazon_connect/models/list_test_case_executions_response.py` |
| `ListTestCaseExecutionsErrorBody` | `amazon_connect/errors/list_test_case_executions_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_test_cases

- **Route**: `GET /test-cases-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_test_cases(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListTestCasesResponse`
- **Returns (raw)**: `ApiResult[ListTestCasesResponse, ListTestCasesErrorBody]`
- **Error**: `ListTestCasesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTestCasesResponse` | `amazon_connect/models/list_test_cases_response.py` |
| `ListTestCasesErrorBody` | `amazon_connect/errors/list_test_cases_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_traffic_distribution_groups

- **Route**: `GET /traffic-distribution-groups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_traffic_distribution_groups(*, max_results: int | None = None, next_token: str | None = None, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `instance_id` — query `instanceId`
- **Returns (parsed)**: `ListTrafficDistributionGroupsResponse`
- **Returns (raw)**: `ApiResult[ListTrafficDistributionGroupsResponse, ListTrafficDistributionGroupsErrorBody]`
- **Error**: `ListTrafficDistributionGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTrafficDistributionGroupsResponse` | `amazon_connect/models/list_traffic_distribution_groups_response.py` |
| `ListTrafficDistributionGroupsErrorBody` | `amazon_connect/errors/list_traffic_distribution_groups_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_user_hierarchy_groups

- **Route**: `GET /user-hierarchy-groups-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_user_hierarchy_groups(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListUserHierarchyGroupsResponse`
- **Returns (raw)**: `ApiResult[ListUserHierarchyGroupsResponse, ListUserHierarchyGroupsErrorBody]`
- **Error**: `ListUserHierarchyGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUserHierarchyGroupsResponse` | `amazon_connect/models/list_user_hierarchy_groups_response.py` |
| `ListUserHierarchyGroupsErrorBody` | `amazon_connect/errors/list_user_hierarchy_groups_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_user_proficiencies

- **Route**: `GET /users/{InstanceId}/{UserId}/proficiencies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_user_proficiencies(instance_id: str, user_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `user_id` — path `UserId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListUserProficienciesResponse`
- **Returns (raw)**: `ApiResult[ListUserProficienciesResponse, ListUserProficienciesErrorBody]`
- **Error**: `ListUserProficienciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUserProficienciesResponse` | `amazon_connect/models/list_user_proficiencies_response.py` |
| `ListUserProficienciesErrorBody` | `amazon_connect/errors/list_user_proficiencies_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.list_users

- **Route**: `GET /users-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_users(instance_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListUsersResponse`
- **Returns (raw)**: `ApiResult[ListUsersResponse, ListUsersErrorBody]`
- **Error**: `ListUsersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListUsersResponse` | `amazon_connect/models/list_users_response.py` |
| `ListUsersErrorBody` | `amazon_connect/errors/list_users_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.opt_out_speaker

- **Route**: `POST /#OptOutSpeaker`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def opt_out_speaker(x_amz_target: XAmzTargetOptOutSpeakerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OptOutSpeakerErrorBody]`
- **Error**: `OptOutSpeakerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOptOutSpeakerOrStr` | `amazon_connect/models/enums/x_amz_target_opt_out_speaker.py` |
| `OptOutSpeakerErrorBody` | `amazon_connect/errors/opt_out_speaker_error.py` |

### client.operations.pause_campaign

- **Route**: `POST /campaigns/{id}/pause`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def pause_campaign(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PauseCampaignErrorBody]`
- **Error**: `PauseCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PauseCampaignErrorBody` | `amazon_connect/errors/pause_campaign_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.pause_campaign1

- **Route**: `POST /v2/campaigns/{id}/pause`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def pause_campaign1(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PauseCampaign1ErrorBody]`
- **Error**: `PauseCampaign1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PauseCampaign1ErrorBody` | `amazon_connect/errors/pause_campaign1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.put_case_event_configuration

- **Route**: `PUT /domains/{domainId}/case-event-configuration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def put_case_event_configuration(domain_id: str, *, body: GetCaseEventConfigurationResponse | GetCaseEventConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutCaseEventConfigurationErrorBody]`
- **Error**: `PutCaseEventConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCaseEventConfigurationResponse` | `amazon_connect/models/get_case_event_configuration_response.py` |
| `GetCaseEventConfigurationResponseDict` | `amazon_connect/models/get_case_event_configuration_response.py` |
| `PutCaseEventConfigurationErrorBody` | `amazon_connect/errors/put_case_event_configuration_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.put_dial_request_batch

- **Route**: `PUT /campaigns/{id}/dial-requests`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def put_dial_request_batch(id_: str, *, body: CampaignsDialRequestsRequest | CampaignsDialRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `PutDialRequestBatchResponse`
- **Returns (raw)**: `ApiResult[PutDialRequestBatchResponse, PutDialRequestBatchErrorBody]`
- **Error**: `PutDialRequestBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsDialRequestsRequest` | `amazon_connect/models/campaigns_dial_requests_request.py` |
| `CampaignsDialRequestsRequestDict` | `amazon_connect/models/campaigns_dial_requests_request.py` |
| `PutDialRequestBatchResponse` | `amazon_connect/models/put_dial_request_batch_response.py` |
| `PutDialRequestBatchErrorBody` | `amazon_connect/errors/put_dial_request_batch_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.put_outbound_request_batch

- **Route**: `PUT /v2/campaigns/{id}/outbound-requests`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def put_outbound_request_batch(id_: str, *, body: V2CampaignsOutboundRequestsRequest | V2CampaignsOutboundRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `PutOutboundRequestBatchResponse`
- **Returns (raw)**: `ApiResult[PutOutboundRequestBatchResponse, PutOutboundRequestBatchErrorBody]`
- **Error**: `PutOutboundRequestBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsOutboundRequestsRequest` | `amazon_connect/models/v2_campaigns_outbound_requests_request.py` |
| `V2CampaignsOutboundRequestsRequestDict` | `amazon_connect/models/v2_campaigns_outbound_requests_request.py` |
| `PutOutboundRequestBatchResponse` | `amazon_connect/models/put_outbound_request_batch_response.py` |
| `PutOutboundRequestBatchErrorBody` | `amazon_connect/errors/put_outbound_request_batch_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.put_profile_outbound_request_batch

- **Route**: `PUT /v2/campaigns/{id}/profile-outbound-requests`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def put_profile_outbound_request_batch(id_: str, *, body: V2CampaignsProfileOutboundRequestsRequest | V2CampaignsProfileOutboundRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `PutProfileOutboundRequestBatchResponse`
- **Returns (raw)**: `ApiResult[PutProfileOutboundRequestBatchResponse, PutProfileOutboundRequestBatchErrorBody]`
- **Error**: `PutProfileOutboundRequestBatchErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsProfileOutboundRequestsRequest` | `amazon_connect/models/v2_campaigns_profile_outbound_requests_request.py` |
| `V2CampaignsProfileOutboundRequestsRequestDict` | `amazon_connect/models/v2_campaigns_profile_outbound_requests_request.py` |
| `PutProfileOutboundRequestBatchResponse` | `amazon_connect/models/put_profile_outbound_request_batch_response.py` |
| `PutProfileOutboundRequestBatchErrorBody` | `amazon_connect/errors/put_profile_outbound_request_batch_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.replicate_instance

- **Route**: `POST /instance/{InstanceId}/replicate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replicate_instance(instance_id: str, *, body: InstanceReplicateRequest | InstanceReplicateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `ReplicateInstanceResponse`
- **Returns (raw)**: `ApiResult[ReplicateInstanceResponse, ReplicateInstanceErrorBody]`
- **Error**: `ReplicateInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceReplicateRequest` | `amazon_connect/models/instance_replicate_request.py` |
| `InstanceReplicateRequestDict` | `amazon_connect/models/instance_replicate_request.py` |
| `ReplicateInstanceResponse` | `amazon_connect/models/replicate_instance_response.py` |
| `ReplicateInstanceErrorBody` | `amazon_connect/errors/replicate_instance_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.resume_campaign

- **Route**: `POST /campaigns/{id}/resume`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def resume_campaign(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ResumeCampaignErrorBody]`
- **Error**: `ResumeCampaignErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResumeCampaignErrorBody` | `amazon_connect/errors/resume_campaign_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.resume_campaign1

- **Route**: `POST /v2/campaigns/{id}/resume`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def resume_campaign1(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ResumeCampaign1ErrorBody]`
- **Error**: `ResumeCampaign1ErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResumeCampaign1ErrorBody` | `amazon_connect/errors/resume_campaign1_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.search_agent_statuses

- **Route**: `POST /search-agent-statuses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_agent_statuses(*, body: SearchAgentStatusesRequest | SearchAgentStatusesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchAgentStatusesResponse`
- **Returns (raw)**: `ApiResult[SearchAgentStatusesResponse, SearchAgentStatusesErrorBody]`
- **Error**: `SearchAgentStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchAgentStatusesRequest` | `amazon_connect/models/search_agent_statuses_request.py` |
| `SearchAgentStatusesRequestDict` | `amazon_connect/models/search_agent_statuses_request.py` |
| `SearchAgentStatusesResponse` | `amazon_connect/models/search_agent_statuses_response.py` |
| `SearchAgentStatusesErrorBody` | `amazon_connect/errors/search_agent_statuses_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_all_related_items

- **Route**: `POST /domains/{domainId}/related-items-search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def search_all_related_items(domain_id: str, *, body: DomainsRelatedItemsSearchRequest | DomainsRelatedItemsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `SearchAllRelatedItemsResponse`
- **Returns (raw)**: `ApiResult[SearchAllRelatedItemsResponse, SearchAllRelatedItemsErrorBody]`
- **Error**: `SearchAllRelatedItemsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRelatedItemsSearchRequest` | `amazon_connect/models/domains_related_items_search_request.py` |
| `DomainsRelatedItemsSearchRequestDict` | `amazon_connect/models/domains_related_items_search_request.py` |
| `SearchAllRelatedItemsResponse` | `amazon_connect/models/search_all_related_items_response.py` |
| `SearchAllRelatedItemsErrorBody` | `amazon_connect/errors/search_all_related_items_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.search_cases

- **Route**: `POST /domains/{domainId}/cases-search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def search_cases(domain_id: str, *, body: DomainsCasesSearchRequest | DomainsCasesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`
- **Params**: `domain_id` — path `domainId` · `body` — JSON body
- **Returns (parsed)**: `SearchCasesResponse`
- **Returns (raw)**: `ApiResult[SearchCasesResponse, SearchCasesErrorBody]`
- **Error**: `SearchCasesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesSearchRequest` | `amazon_connect/models/domains_cases_search_request.py` |
| `DomainsCasesSearchRequestDict` | `amazon_connect/models/domains_cases_search_request.py` |
| `SearchCasesResponse` | `amazon_connect/models/search_cases_response.py` |
| `SearchCasesErrorBody` | `amazon_connect/errors/search_cases_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.search_contact_evaluations

- **Route**: `POST /search-contact-evaluations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_contact_evaluations(*, body: SearchContactEvaluationsRequest | SearchContactEvaluationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchContactEvaluationsResponse`
- **Returns (raw)**: `ApiResult[SearchContactEvaluationsResponse, SearchContactEvaluationsErrorBody]`
- **Error**: `SearchContactEvaluationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchContactEvaluationsRequest` | `amazon_connect/models/search_contact_evaluations_request.py` |
| `SearchContactEvaluationsRequestDict` | `amazon_connect/models/search_contact_evaluations_request.py` |
| `SearchContactEvaluationsResponse` | `amazon_connect/models/search_contact_evaluations_response.py` |
| `SearchContactEvaluationsErrorBody` | `amazon_connect/errors/search_contact_evaluations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_contact_flow_modules

- **Route**: `POST /search-contact-flow-modules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_contact_flow_modules(*, body: SearchContactFlowModulesRequest | SearchContactFlowModulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchContactFlowModulesResponse`
- **Returns (raw)**: `ApiResult[SearchContactFlowModulesResponse, SearchContactFlowModulesErrorBody]`
- **Error**: `SearchContactFlowModulesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchContactFlowModulesRequest` | `amazon_connect/models/search_contact_flow_modules_request.py` |
| `SearchContactFlowModulesRequestDict` | `amazon_connect/models/search_contact_flow_modules_request.py` |
| `SearchContactFlowModulesResponse` | `amazon_connect/models/search_contact_flow_modules_response.py` |
| `SearchContactFlowModulesErrorBody` | `amazon_connect/errors/search_contact_flow_modules_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_contact_flows

- **Route**: `POST /search-contact-flows`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_contact_flows(*, body: SearchContactFlowsRequest | SearchContactFlowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchContactFlowsResponse`
- **Returns (raw)**: `ApiResult[SearchContactFlowsResponse, SearchContactFlowsErrorBody]`
- **Error**: `SearchContactFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchContactFlowsRequest` | `amazon_connect/models/search_contact_flows_request.py` |
| `SearchContactFlowsRequestDict` | `amazon_connect/models/search_contact_flows_request.py` |
| `SearchContactFlowsResponse` | `amazon_connect/models/search_contact_flows_response.py` |
| `SearchContactFlowsErrorBody` | `amazon_connect/errors/search_contact_flows_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_data_tables

- **Route**: `POST /search-data-tables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_data_tables(*, body: SearchDataTablesRequest | SearchDataTablesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchDataTablesResponse`
- **Returns (raw)**: `ApiResult[SearchDataTablesResponse, SearchDataTablesErrorBody]`
- **Error**: `SearchDataTablesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchDataTablesRequest` | `amazon_connect/models/search_data_tables_request.py` |
| `SearchDataTablesRequestDict` | `amazon_connect/models/search_data_tables_request.py` |
| `SearchDataTablesResponse` | `amazon_connect/models/search_data_tables_response.py` |
| `SearchDataTablesErrorBody` | `amazon_connect/errors/search_data_tables_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_email_addresses

- **Route**: `POST /search-email-addresses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_email_addresses(*, body: SearchEmailAddressesRequest | SearchEmailAddressesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchEmailAddressesResponse`
- **Returns (raw)**: `ApiResult[SearchEmailAddressesResponse, SearchEmailAddressesErrorBody]`
- **Error**: `SearchEmailAddressesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchEmailAddressesRequest` | `amazon_connect/models/search_email_addresses_request.py` |
| `SearchEmailAddressesRequestDict` | `amazon_connect/models/search_email_addresses_request.py` |
| `SearchEmailAddressesResponse` | `amazon_connect/models/search_email_addresses_response.py` |
| `SearchEmailAddressesErrorBody` | `amazon_connect/errors/search_email_addresses_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_evaluation_forms

- **Route**: `POST /search-evaluation-forms`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_evaluation_forms(*, body: SearchEvaluationFormsRequest | SearchEvaluationFormsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchEvaluationFormsResponse`
- **Returns (raw)**: `ApiResult[SearchEvaluationFormsResponse, SearchEvaluationFormsErrorBody]`
- **Error**: `SearchEvaluationFormsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchEvaluationFormsRequest` | `amazon_connect/models/search_evaluation_forms_request.py` |
| `SearchEvaluationFormsRequestDict` | `amazon_connect/models/search_evaluation_forms_request.py` |
| `SearchEvaluationFormsResponse` | `amazon_connect/models/search_evaluation_forms_response.py` |
| `SearchEvaluationFormsErrorBody` | `amazon_connect/errors/search_evaluation_forms_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_hours_of_operation_overrides

- **Route**: `POST /search-hours-of-operation-overrides`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_hours_of_operation_overrides(*, body: SearchHoursOfOperationOverridesRequest | SearchHoursOfOperationOverridesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchHoursOfOperationOverridesResponse`
- **Returns (raw)**: `ApiResult[SearchHoursOfOperationOverridesResponse, SearchHoursOfOperationOverridesErrorBody]`
- **Error**: `SearchHoursOfOperationOverridesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchHoursOfOperationOverridesRequest` | `amazon_connect/models/search_hours_of_operation_overrides_request.py` |
| `SearchHoursOfOperationOverridesRequestDict` | `amazon_connect/models/search_hours_of_operation_overrides_request.py` |
| `SearchHoursOfOperationOverridesResponse` | `amazon_connect/models/search_hours_of_operation_overrides_response.py` |
| `SearchHoursOfOperationOverridesErrorBody` | `amazon_connect/errors/search_hours_of_operation_overrides_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_hours_of_operations

- **Route**: `POST /search-hours-of-operations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_hours_of_operations(*, body: SearchHoursOfOperationsRequest | SearchHoursOfOperationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchHoursOfOperationsResponse`
- **Returns (raw)**: `ApiResult[SearchHoursOfOperationsResponse, SearchHoursOfOperationsErrorBody]`
- **Error**: `SearchHoursOfOperationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchHoursOfOperationsRequest` | `amazon_connect/models/search_hours_of_operations_request.py` |
| `SearchHoursOfOperationsRequestDict` | `amazon_connect/models/search_hours_of_operations_request.py` |
| `SearchHoursOfOperationsResponse` | `amazon_connect/models/search_hours_of_operations_response.py` |
| `SearchHoursOfOperationsErrorBody` | `amazon_connect/errors/search_hours_of_operations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_metrics

- **Route**: `POST /search-metrics`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_metrics(*, body: SearchMetricsRequest | SearchMetricsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchMetricsResponse`
- **Returns (raw)**: `ApiResult[SearchMetricsResponse, SearchMetricsErrorBody]`
- **Error**: `SearchMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchMetricsRequest` | `amazon_connect/models/search_metrics_request.py` |
| `SearchMetricsRequestDict` | `amazon_connect/models/search_metrics_request.py` |
| `SearchMetricsResponse` | `amazon_connect/models/search_metrics_response.py` |
| `SearchMetricsErrorBody` | `amazon_connect/errors/search_metrics_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_notifications

- **Route**: `POST /search-notifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_notifications(*, body: SearchNotificationsRequest | SearchNotificationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchNotificationsResponse`
- **Returns (raw)**: `ApiResult[SearchNotificationsResponse, SearchNotificationsErrorBody]`
- **Error**: `SearchNotificationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchNotificationsRequest` | `amazon_connect/models/search_notifications_request.py` |
| `SearchNotificationsRequestDict` | `amazon_connect/models/search_notifications_request.py` |
| `SearchNotificationsResponse` | `amazon_connect/models/search_notifications_response.py` |
| `SearchNotificationsErrorBody` | `amazon_connect/errors/search_notifications_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_predefined_attributes

- **Route**: `POST /search-predefined-attributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_predefined_attributes(*, body: SearchPredefinedAttributesRequest | SearchPredefinedAttributesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchPredefinedAttributesResponse`
- **Returns (raw)**: `ApiResult[SearchPredefinedAttributesResponse, SearchPredefinedAttributesErrorBody]`
- **Error**: `SearchPredefinedAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchPredefinedAttributesRequest` | `amazon_connect/models/search_predefined_attributes_request.py` |
| `SearchPredefinedAttributesRequestDict` | `amazon_connect/models/search_predefined_attributes_request.py` |
| `SearchPredefinedAttributesResponse` | `amazon_connect/models/search_predefined_attributes_response.py` |
| `SearchPredefinedAttributesErrorBody` | `amazon_connect/errors/search_predefined_attributes_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_prompts

- **Route**: `POST /search-prompts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_prompts(*, body: SearchPromptsRequest | SearchPromptsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchPromptsResponse`
- **Returns (raw)**: `ApiResult[SearchPromptsResponse, SearchPromptsErrorBody]`
- **Error**: `SearchPromptsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchPromptsRequest` | `amazon_connect/models/search_prompts_request.py` |
| `SearchPromptsRequestDict` | `amazon_connect/models/search_prompts_request.py` |
| `SearchPromptsResponse` | `amazon_connect/models/search_prompts_response.py` |
| `SearchPromptsErrorBody` | `amazon_connect/errors/search_prompts_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_queues

- **Route**: `POST /search-queues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_queues(*, body: SearchQueuesRequest | SearchQueuesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchQueuesResponse`
- **Returns (raw)**: `ApiResult[SearchQueuesResponse, SearchQueuesErrorBody]`
- **Error**: `SearchQueuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchQueuesRequest` | `amazon_connect/models/search_queues_request.py` |
| `SearchQueuesRequestDict` | `amazon_connect/models/search_queues_request.py` |
| `SearchQueuesResponse` | `amazon_connect/models/search_queues_response.py` |
| `SearchQueuesErrorBody` | `amazon_connect/errors/search_queues_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_quick_connects

- **Route**: `POST /search-quick-connects`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_quick_connects(*, body: SearchQuickConnectsRequest | SearchQuickConnectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchQuickConnectsResponse`
- **Returns (raw)**: `ApiResult[SearchQuickConnectsResponse, SearchQuickConnectsErrorBody]`
- **Error**: `SearchQuickConnectsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchQuickConnectsRequest` | `amazon_connect/models/search_quick_connects_request.py` |
| `SearchQuickConnectsRequestDict` | `amazon_connect/models/search_quick_connects_request.py` |
| `SearchQuickConnectsResponse` | `amazon_connect/models/search_quick_connects_response.py` |
| `SearchQuickConnectsErrorBody` | `amazon_connect/errors/search_quick_connects_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_recommendations

- **Route**: `POST /domains/{DomainName}/recommendations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def search_recommendations(domain_name: str, *, body: DomainsRecommendationsRequest | DomainsRecommendationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `SearchRecommendationsResponse`
- **Returns (raw)**: `ApiResult[SearchRecommendationsResponse, SearchRecommendationsErrorBody]`
- **Error**: `SearchRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsRecommendationsRequest` | `amazon_connect/models/domains_recommendations_request.py` |
| `DomainsRecommendationsRequestDict` | `amazon_connect/models/domains_recommendations_request.py` |
| `SearchRecommendationsResponse` | `amazon_connect/models/search_recommendations_response.py` |
| `SearchRecommendationsErrorBody` | `amazon_connect/errors/search_recommendations_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.operations.search_related_items

- **Route**: `POST /domains/{domainId}/cases/{caseId}/related-items-search`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def search_related_items(domain_id: str, case_id: str, *, body: DomainsCasesRelatedItemsSearchRequest | DomainsCasesRelatedItemsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId` · `body` — JSON body
- **Returns (parsed)**: `SearchRelatedItemsResponse`
- **Returns (raw)**: `ApiResult[SearchRelatedItemsResponse, SearchRelatedItemsErrorBody]`
- **Error**: `SearchRelatedItemsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesRelatedItemsSearchRequest` | `amazon_connect/models/domains_cases_related_items_search_request.py` |
| `DomainsCasesRelatedItemsSearchRequestDict` | `amazon_connect/models/domains_cases_related_items_search_request.py` |
| `SearchRelatedItemsResponse` | `amazon_connect/models/search_related_items_response.py` |
| `SearchRelatedItemsErrorBody` | `amazon_connect/errors/search_related_items_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.search_resource_tags

- **Route**: `POST /search-resource-tags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_resource_tags(*, body: SearchResourceTagsRequest | SearchResourceTagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchResourceTagsResponse`
- **Returns (raw)**: `ApiResult[SearchResourceTagsResponse, SearchResourceTagsErrorBody]`
- **Error**: `SearchResourceTagsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchResourceTagsRequest` | `amazon_connect/models/search_resource_tags_request.py` |
| `SearchResourceTagsRequestDict` | `amazon_connect/models/search_resource_tags_request.py` |
| `SearchResourceTagsResponse` | `amazon_connect/models/search_resource_tags_response.py` |
| `SearchResourceTagsErrorBody` | `amazon_connect/errors/search_resource_tags_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_routing_profiles

- **Route**: `POST /search-routing-profiles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_routing_profiles(*, body: SearchRoutingProfilesRequest | SearchRoutingProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchRoutingProfilesResponse`
- **Returns (raw)**: `ApiResult[SearchRoutingProfilesResponse, SearchRoutingProfilesErrorBody]`
- **Error**: `SearchRoutingProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchRoutingProfilesRequest` | `amazon_connect/models/search_routing_profiles_request.py` |
| `SearchRoutingProfilesRequestDict` | `amazon_connect/models/search_routing_profiles_request.py` |
| `SearchRoutingProfilesResponse` | `amazon_connect/models/search_routing_profiles_response.py` |
| `SearchRoutingProfilesErrorBody` | `amazon_connect/errors/search_routing_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_rules

- **Route**: `POST /search-rules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_rules(*, body: SearchRulesRequest | SearchRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchRulesResponse`
- **Returns (raw)**: `ApiResult[SearchRulesResponse, SearchRulesErrorBody]`
- **Error**: `SearchRulesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchRulesRequest` | `amazon_connect/models/search_rules_request.py` |
| `SearchRulesRequestDict` | `amazon_connect/models/search_rules_request.py` |
| `SearchRulesResponse` | `amazon_connect/models/search_rules_response.py` |
| `SearchRulesErrorBody` | `amazon_connect/errors/search_rules_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_security_profiles

- **Route**: `POST /search-security-profiles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_security_profiles(*, body: SearchSecurityProfilesRequest | SearchSecurityProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchSecurityProfilesResponse`
- **Returns (raw)**: `ApiResult[SearchSecurityProfilesResponse, SearchSecurityProfilesErrorBody]`
- **Error**: `SearchSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchSecurityProfilesRequest` | `amazon_connect/models/search_security_profiles_request.py` |
| `SearchSecurityProfilesRequestDict` | `amazon_connect/models/search_security_profiles_request.py` |
| `SearchSecurityProfilesResponse` | `amazon_connect/models/search_security_profiles_response.py` |
| `SearchSecurityProfilesErrorBody` | `amazon_connect/errors/search_security_profiles_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_test_cases

- **Route**: `POST /search-test-cases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_test_cases(*, body: SearchTestCasesRequest | SearchTestCasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchTestCasesResponse`
- **Returns (raw)**: `ApiResult[SearchTestCasesResponse, SearchTestCasesErrorBody]`
- **Error**: `SearchTestCasesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchTestCasesRequest` | `amazon_connect/models/search_test_cases_request.py` |
| `SearchTestCasesRequestDict` | `amazon_connect/models/search_test_cases_request.py` |
| `SearchTestCasesResponse` | `amazon_connect/models/search_test_cases_response.py` |
| `SearchTestCasesErrorBody` | `amazon_connect/errors/search_test_cases_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_user_hierarchy_groups

- **Route**: `POST /search-user-hierarchy-groups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_user_hierarchy_groups(*, body: SearchUserHierarchyGroupsRequest | SearchUserHierarchyGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchUserHierarchyGroupsResponse`
- **Returns (raw)**: `ApiResult[SearchUserHierarchyGroupsResponse, SearchUserHierarchyGroupsErrorBody]`
- **Error**: `SearchUserHierarchyGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchUserHierarchyGroupsRequest` | `amazon_connect/models/search_user_hierarchy_groups_request.py` |
| `SearchUserHierarchyGroupsRequestDict` | `amazon_connect/models/search_user_hierarchy_groups_request.py` |
| `SearchUserHierarchyGroupsResponse` | `amazon_connect/models/search_user_hierarchy_groups_response.py` |
| `SearchUserHierarchyGroupsErrorBody` | `amazon_connect/errors/search_user_hierarchy_groups_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_users

- **Route**: `POST /search-users`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_users(*, body: SearchUsersRequest | SearchUsersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchUsersResponse`
- **Returns (raw)**: `ApiResult[SearchUsersResponse, SearchUsersErrorBody]`
- **Error**: `SearchUsersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchUsersRequest` | `amazon_connect/models/search_users_request.py` |
| `SearchUsersRequestDict` | `amazon_connect/models/search_users_request.py` |
| `SearchUsersResponse` | `amazon_connect/models/search_users_response.py` |
| `SearchUsersErrorBody` | `amazon_connect/errors/search_users_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_views

- **Route**: `POST /search-views`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_views(*, body: SearchViewsRequest | SearchViewsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchViewsResponse`
- **Returns (raw)**: `ApiResult[SearchViewsResponse, SearchViewsErrorBody]`
- **Error**: `SearchViewsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchViewsRequest` | `amazon_connect/models/search_views_request.py` |
| `SearchViewsRequestDict` | `amazon_connect/models/search_views_request.py` |
| `SearchViewsResponse` | `amazon_connect/models/search_views_response.py` |
| `SearchViewsErrorBody` | `amazon_connect/errors/search_views_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_vocabularies

- **Route**: `POST /vocabulary-summary/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_vocabularies(instance_id: str, *, body: VocabularySummaryRequest | VocabularySummaryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `SearchVocabulariesResponse`
- **Returns (raw)**: `ApiResult[SearchVocabulariesResponse, SearchVocabulariesErrorBody]`
- **Error**: `SearchVocabulariesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VocabularySummaryRequest` | `amazon_connect/models/vocabulary_summary_request.py` |
| `VocabularySummaryRequestDict` | `amazon_connect/models/vocabulary_summary_request.py` |
| `SearchVocabulariesResponse` | `amazon_connect/models/search_vocabularies_response.py` |
| `SearchVocabulariesErrorBody` | `amazon_connect/errors/search_vocabularies_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_workspace_associations

- **Route**: `POST /search-workspace-associations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_workspace_associations(*, body: SearchWorkspaceAssociationsRequest | SearchWorkspaceAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchWorkspaceAssociationsResponse`
- **Returns (raw)**: `ApiResult[SearchWorkspaceAssociationsResponse, SearchWorkspaceAssociationsErrorBody]`
- **Error**: `SearchWorkspaceAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchWorkspaceAssociationsRequest` | `amazon_connect/models/search_workspace_associations_request.py` |
| `SearchWorkspaceAssociationsRequestDict` | `amazon_connect/models/search_workspace_associations_request.py` |
| `SearchWorkspaceAssociationsResponse` | `amazon_connect/models/search_workspace_associations_response.py` |
| `SearchWorkspaceAssociationsErrorBody` | `amazon_connect/errors/search_workspace_associations_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.search_workspaces

- **Route**: `POST /search-workspaces`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_workspaces(*, body: SearchWorkspacesRequest | SearchWorkspacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchWorkspacesResponse`
- **Returns (raw)**: `ApiResult[SearchWorkspacesResponse, SearchWorkspacesErrorBody]`
- **Error**: `SearchWorkspacesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchWorkspacesRequest` | `amazon_connect/models/search_workspaces_request.py` |
| `SearchWorkspacesRequestDict` | `amazon_connect/models/search_workspaces_request.py` |
| `SearchWorkspacesResponse` | `amazon_connect/models/search_workspaces_response.py` |
| `SearchWorkspacesErrorBody` | `amazon_connect/errors/search_workspaces_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.send_chat_integration_event

- **Route**: `POST /chat-integration-event`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_chat_integration_event(*, body: ChatIntegrationEventRequest | ChatIntegrationEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SendChatIntegrationEventResponse`
- **Returns (raw)**: `ApiResult[SendChatIntegrationEventResponse, SendChatIntegrationEventErrorBody]`
- **Error**: `SendChatIntegrationEventErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ChatIntegrationEventRequest` | `amazon_connect/models/chat_integration_event_request.py` |
| `ChatIntegrationEventRequestDict` | `amazon_connect/models/chat_integration_event_request.py` |
| `SendChatIntegrationEventResponse` | `amazon_connect/models/send_chat_integration_event_response.py` |
| `SendChatIntegrationEventErrorBody` | `amazon_connect/errors/send_chat_integration_event_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.send_outbound_email

- **Route**: `PUT /instance/{InstanceId}/outbound-email`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_outbound_email(instance_id: str, *, body: InstanceOutboundEmailRequest | InstanceOutboundEmailRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SendOutboundEmailErrorBody]`
- **Error**: `SendOutboundEmailErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceOutboundEmailRequest` | `amazon_connect/models/instance_outbound_email_request.py` |
| `InstanceOutboundEmailRequestDict` | `amazon_connect/models/instance_outbound_email_request.py` |
| `SendOutboundEmailErrorBody` | `amazon_connect/errors/send_outbound_email_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.send_outbound_web_notification

- **Route**: `POST /instance/{InstanceId}/outbound-web-notification`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_outbound_web_notification(instance_id: str, *, body: InstanceOutboundWebNotificationRequest | InstanceOutboundWebNotificationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SendOutboundWebNotificationErrorBody]`
- **Error**: `SendOutboundWebNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstanceOutboundWebNotificationRequest` | `amazon_connect/models/instance_outbound_web_notification_request.py` |
| `InstanceOutboundWebNotificationRequestDict` | `amazon_connect/models/instance_outbound_web_notification_request.py` |
| `SendOutboundWebNotificationErrorBody` | `amazon_connect/errors/send_outbound_web_notification_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.start_evaluation_form_validation

- **Route**: `POST /evaluation-forms/{InstanceId}/{EvaluationFormId}/validate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_evaluation_form_validation(instance_id: str, evaluation_form_id: str, *, body: EvaluationFormsValidateRequest | EvaluationFormsValidateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_form_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_form_id` — path `EvaluationFormId` · `body` — JSON body
- **Returns (parsed)**: `StartEvaluationFormValidationResponse`
- **Returns (raw)**: `ApiResult[StartEvaluationFormValidationResponse, StartEvaluationFormValidationErrorBody]`
- **Error**: `StartEvaluationFormValidationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EvaluationFormsValidateRequest` | `amazon_connect/models/evaluation_forms_validate_request.py` |
| `EvaluationFormsValidateRequestDict` | `amazon_connect/models/evaluation_forms_validate_request.py` |
| `StartEvaluationFormValidationResponse` | `amazon_connect/models/start_evaluation_form_validation_response.py` |
| `StartEvaluationFormValidationErrorBody` | `amazon_connect/errors/start_evaluation_form_validation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.start_merge_cases

- **Route**: `POST /domains/{domainId}/cases/{caseId}/merge`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_case_rules_api`
- **Signature**: `def start_merge_cases(domain_id: str, case_id: str, *, body: DomainsCasesMergeRequest | DomainsCasesMergeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_id`, `case_id`
- **Params**: `domain_id` — path `domainId` · `case_id` — path `caseId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartMergeCasesErrorBody]`
- **Error**: `StartMergeCasesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `CasesServiceQuotaExceededException` [402] · `CasesAccessDeniedException` [403] · `CasesResourceNotFoundException` [404] · `CasesConflictException` [409] · `CasesThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsCasesMergeRequest` | `amazon_connect/models/domains_cases_merge_request.py` |
| `DomainsCasesMergeRequestDict` | `amazon_connect/models/domains_cases_merge_request.py` |
| `StartMergeCasesErrorBody` | `amazon_connect/errors/start_merge_cases_error.py` |
| `ValidationException` | `amazon_connect/models/validation_exception.py` |
| `CasesServiceQuotaExceededException` | `amazon_connect/models/cases_service_quota_exceeded_exception.py` |
| `CasesAccessDeniedException` | `amazon_connect/models/cases_access_denied_exception.py` |
| `CasesResourceNotFoundException` | `amazon_connect/models/cases_resource_not_found_exception.py` |
| `CasesConflictException` | `amazon_connect/models/cases_conflict_exception.py` |
| `CasesThrottlingException` | `amazon_connect/models/cases_throttling_exception.py` |
| `InternalServerException` | `amazon_connect/models/internal_server_exception.py` |

### client.operations.start_test_case_execution

- **Route**: `PUT /test-cases/{InstanceId}/{TestCaseId}/start-execution`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_test_case_execution(instance_id: str, test_case_id: str, *, body: TestCasesStartExecutionRequest | TestCasesStartExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_id` — path `TestCaseId` · `body` — JSON body
- **Returns (parsed)**: `StartTestCaseExecutionResponse`
- **Returns (raw)**: `ApiResult[StartTestCaseExecutionResponse, StartTestCaseExecutionErrorBody]`
- **Error**: `StartTestCaseExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestCasesStartExecutionRequest` | `amazon_connect/models/test_cases_start_execution_request.py` |
| `TestCasesStartExecutionRequestDict` | `amazon_connect/models/test_cases_start_execution_request.py` |
| `StartTestCaseExecutionResponse` | `amazon_connect/models/start_test_case_execution_response.py` |
| `StartTestCaseExecutionErrorBody` | `amazon_connect/errors/start_test_case_execution_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.stop_test_case_execution

- **Route**: `POST /test-cases/{InstanceId}/{TestCaseId}/{TestCaseExecutionId}/stop-execution`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_test_case_execution(instance_id: str, test_case_execution_id: str, test_case_id: str, *, body: TestCasesTestCaseExecutionIdStopExecutionRequest | TestCasesTestCaseExecutionIdStopExecutionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `test_case_execution_id`, `test_case_id`
- **Params**: `instance_id` — path `InstanceId` · `test_case_execution_id` — path `TestCaseExecutionId` · `test_case_id` — path `TestCaseId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopTestCaseExecutionErrorBody]`
- **Error**: `StopTestCaseExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestCasesTestCaseExecutionIdStopExecutionRequest` | `amazon_connect/models/test_cases_test_case_execution_id_stop_execution_request.py` |
| `TestCasesTestCaseExecutionIdStopExecutionRequestDict` | `amazon_connect/models/test_cases_test_case_execution_id_stop_execution_request.py` |
| `StopTestCaseExecutionErrorBody` | `amazon_connect/errors/stop_test_case_execution_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.submit_contact_evaluation

- **Route**: `POST /contact-evaluations/{InstanceId}/{EvaluationId}/submit`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def submit_contact_evaluation(instance_id: str, evaluation_id: str, *, body: ContactEvaluationsSubmitRequest | ContactEvaluationsSubmitRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `evaluation_id`
- **Params**: `instance_id` — path `InstanceId` · `evaluation_id` — path `EvaluationId` · `body` — JSON body
- **Returns (parsed)**: `SubmitContactEvaluationResponse`
- **Returns (raw)**: `ApiResult[SubmitContactEvaluationResponse, SubmitContactEvaluationErrorBody]`
- **Error**: `SubmitContactEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactEvaluationsSubmitRequest` | `amazon_connect/models/contact_evaluations_submit_request.py` |
| `ContactEvaluationsSubmitRequestDict` | `amazon_connect/models/contact_evaluations_submit_request.py` |
| `SubmitContactEvaluationResponse` | `amazon_connect/models/submit_contact_evaluation_response.py` |
| `SubmitContactEvaluationErrorBody` | `amazon_connect/errors/submit_contact_evaluation_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_authentication_profile

- **Route**: `POST /authentication-profiles/{InstanceId}/{AuthenticationProfileId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_authentication_profile(authentication_profile_id: str, instance_id: str, *, body: AuthenticationProfilesRequest | AuthenticationProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authentication_profile_id`, `instance_id`
- **Params**: `authentication_profile_id` — path `AuthenticationProfileId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateAuthenticationProfileErrorBody]`
- **Error**: `UpdateAuthenticationProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthenticationProfilesRequest` | `amazon_connect/models/authentication_profiles_request.py` |
| `AuthenticationProfilesRequestDict` | `amazon_connect/models/authentication_profiles_request.py` |
| `UpdateAuthenticationProfileErrorBody` | `amazon_connect/errors/update_authentication_profile_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_campaign_channel_subtype_config

- **Route**: `POST /v2/campaigns/{id}/channel-subtype-config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_channel_subtype_config(id_: str, *, body: V2CampaignsChannelSubtypeConfigRequest | V2CampaignsChannelSubtypeConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignChannelSubtypeConfigErrorBody]`
- **Error**: `UpdateCampaignChannelSubtypeConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsChannelSubtypeConfigRequest` | `amazon_connect/models/v2_campaigns_channel_subtype_config_request.py` |
| `V2CampaignsChannelSubtypeConfigRequestDict` | `amazon_connect/models/v2_campaigns_channel_subtype_config_request.py` |
| `UpdateCampaignChannelSubtypeConfigErrorBody` | `amazon_connect/errors/update_campaign_channel_subtype_config_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_communication_time

- **Route**: `POST /v2/campaigns/{id}/communication-time`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_communication_time(id_: str, *, body: V2CampaignsCommunicationTimeRequest | V2CampaignsCommunicationTimeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignCommunicationTimeErrorBody]`
- **Error**: `UpdateCampaignCommunicationTimeErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsCommunicationTimeRequest` | `amazon_connect/models/v2_campaigns_communication_time_request.py` |
| `V2CampaignsCommunicationTimeRequestDict` | `amazon_connect/models/v2_campaigns_communication_time_request.py` |
| `UpdateCampaignCommunicationTimeErrorBody` | `amazon_connect/errors/update_campaign_communication_time_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_dialer_config

- **Route**: `POST /campaigns/{id}/dialer-config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_dialer_config(id_: str, *, body: CampaignsDialerConfigRequest | CampaignsDialerConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignDialerConfigErrorBody]`
- **Error**: `UpdateCampaignDialerConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsDialerConfigRequest` | `amazon_connect/models/campaigns_dialer_config_request.py` |
| `CampaignsDialerConfigRequestDict` | `amazon_connect/models/campaigns_dialer_config_request.py` |
| `UpdateCampaignDialerConfigErrorBody` | `amazon_connect/errors/update_campaign_dialer_config_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_entry_limits

- **Route**: `POST /v2/campaigns/{id}/entry-limits`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_entry_limits(id_: str, *, body: V2CampaignsEntryLimitsRequest | V2CampaignsEntryLimitsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignEntryLimitsErrorBody]`
- **Error**: `UpdateCampaignEntryLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsEntryLimitsRequest` | `amazon_connect/models/v2_campaigns_entry_limits_request.py` |
| `V2CampaignsEntryLimitsRequestDict` | `amazon_connect/models/v2_campaigns_entry_limits_request.py` |
| `UpdateCampaignEntryLimitsErrorBody` | `amazon_connect/errors/update_campaign_entry_limits_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_flow_association

- **Route**: `POST /v2/campaigns/{id}/flow`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_flow_association(id_: str, *, body: V2CampaignsFlowRequest | V2CampaignsFlowRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignFlowAssociationErrorBody]`
- **Error**: `UpdateCampaignFlowAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsFlowRequest` | `amazon_connect/models/v2_campaigns_flow_request.py` |
| `V2CampaignsFlowRequestDict` | `amazon_connect/models/v2_campaigns_flow_request.py` |
| `UpdateCampaignFlowAssociationErrorBody` | `amazon_connect/errors/update_campaign_flow_association_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_outbound_call_config

- **Route**: `POST /campaigns/{id}/outbound-call-config`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_outbound_call_config(id_: str, *, body: CampaignsOutboundCallConfigRequest | CampaignsOutboundCallConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignOutboundCallConfigErrorBody]`
- **Error**: `UpdateCampaignOutboundCallConfigErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsThrottlingException` [429] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignsOutboundCallConfigRequest` | `amazon_connect/models/campaigns_outbound_call_config_request.py` |
| `CampaignsOutboundCallConfigRequestDict` | `amazon_connect/models/campaigns_outbound_call_config_request.py` |
| `UpdateCampaignOutboundCallConfigErrorBody` | `amazon_connect/errors/update_campaign_outbound_call_config_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsThrottlingException` | `amazon_connect/models/connect_campaigns_throttling_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_schedule

- **Route**: `POST /v2/campaigns/{id}/schedule`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_schedule(id_: str, *, body: V2CampaignsScheduleRequest | V2CampaignsScheduleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignScheduleErrorBody]`
- **Error**: `UpdateCampaignScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsScheduleRequest` | `amazon_connect/models/v2_campaigns_schedule_request.py` |
| `V2CampaignsScheduleRequestDict` | `amazon_connect/models/v2_campaigns_schedule_request.py` |
| `UpdateCampaignScheduleErrorBody` | `amazon_connect/errors/update_campaign_schedule_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_campaign_source

- **Route**: `POST /v2/campaigns/{id}/source`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_campaigns_api`
- **Signature**: `def update_campaign_source(id_: str, *, body: V2CampaignsSourceRequest | V2CampaignsSourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateCampaignSourceErrorBody]`
- **Error**: `UpdateCampaignSourceErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectCampaignsValidationException` [400] · `ConnectCampaignsAccessDeniedException` [403] · `ConnectCampaignsResourceNotFoundException` [404] · `ConnectCampaignsConflictException` [409] · `ConnectCampaignsInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2CampaignsSourceRequest` | `amazon_connect/models/v2_campaigns_source_request.py` |
| `V2CampaignsSourceRequestDict` | `amazon_connect/models/v2_campaigns_source_request.py` |
| `UpdateCampaignSourceErrorBody` | `amazon_connect/errors/update_campaign_source_error.py` |
| `ConnectCampaignsValidationException` | `amazon_connect/models/connect_campaigns_validation_exception.py` |
| `ConnectCampaignsAccessDeniedException` | `amazon_connect/models/connect_campaigns_access_denied_exception.py` |
| `ConnectCampaignsResourceNotFoundException` | `amazon_connect/models/connect_campaigns_resource_not_found_exception.py` |
| `ConnectCampaignsConflictException` | `amazon_connect/models/connect_campaigns_conflict_exception.py` |
| `ConnectCampaignsInternalServerException` | `amazon_connect/models/connect_campaigns_internal_server_exception.py` |

### client.operations.update_contact_routing_data

- **Route**: `POST /contacts/{InstanceId}/{ContactId}/routing-data`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_routing_data(instance_id: str, contact_id: str, *, body: ContactsRoutingDataRequest | ContactsRoutingDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactRoutingDataErrorBody]`
- **Error**: `UpdateContactRoutingDataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsRoutingDataRequest` | `amazon_connect/models/contacts_routing_data_request.py` |
| `ContactsRoutingDataRequestDict` | `amazon_connect/models/contacts_routing_data_request.py` |
| `UpdateContactRoutingDataErrorBody` | `amazon_connect/errors/update_contact_routing_data_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_cross_region_routing

- **Route**: `PUT /cross-region-routing/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_cross_region_routing(instance_id: str, *, body: CrossRegionRoutingRequest | CrossRegionRoutingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCrossRegionRoutingErrorBody]`
- **Error**: `UpdateCrossRegionRoutingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrossRegionRoutingRequest` | `amazon_connect/models/cross_region_routing_request.py` |
| `CrossRegionRoutingRequestDict` | `amazon_connect/models/cross_region_routing_request.py` |
| `UpdateCrossRegionRoutingErrorBody` | `amazon_connect/errors/update_cross_region_routing_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_outbound_email_contact_message

- **Route**: `PUT /instances/{InstanceId}/contacts/{ContactId}/outbound-email-message`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_outbound_email_contact_message(instance_id: str, contact_id: str, *, body: InstancesContactsOutboundEmailMessageRequest | InstancesContactsOutboundEmailMessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `UpdateOutboundEmailContactMessageResponse`
- **Returns (raw)**: `ApiResult[UpdateOutboundEmailContactMessageResponse, UpdateOutboundEmailContactMessageErrorBody]`
- **Error**: `UpdateOutboundEmailContactMessageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InstancesContactsOutboundEmailMessageRequest` | `amazon_connect/models/instances_contacts_outbound_email_message_request.py` |
| `InstancesContactsOutboundEmailMessageRequestDict` | `amazon_connect/models/instances_contacts_outbound_email_message_request.py` |
| `UpdateOutboundEmailContactMessageResponse` | `amazon_connect/models/update_outbound_email_contact_message_response.py` |
| `UpdateOutboundEmailContactMessageErrorBody` | `amazon_connect/errors/update_outbound_email_contact_message_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_queue_max_contacts

- **Route**: `POST /queues/{InstanceId}/{QueueId}/max-contacts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_queue_max_contacts(instance_id: str, queue_id: str, *, body: QueuesMaxContactsRequest | QueuesMaxContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQueueMaxContactsErrorBody]`
- **Error**: `UpdateQueueMaxContactsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesMaxContactsRequest` | `amazon_connect/models/queues_max_contacts_request.py` |
| `QueuesMaxContactsRequestDict` | `amazon_connect/models/queues_max_contacts_request.py` |
| `UpdateQueueMaxContactsErrorBody` | `amazon_connect/errors/update_queue_max_contacts_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_queue_outbound_caller_config

- **Route**: `POST /queues/{InstanceId}/{QueueId}/outbound-caller-config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_queue_outbound_caller_config(instance_id: str, queue_id: str, *, body: QueuesOutboundCallerConfigRequest | QueuesOutboundCallerConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQueueOutboundCallerConfigErrorBody]`
- **Error**: `UpdateQueueOutboundCallerConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesOutboundCallerConfigRequest` | `amazon_connect/models/queues_outbound_caller_config_request.py` |
| `QueuesOutboundCallerConfigRequestDict` | `amazon_connect/models/queues_outbound_caller_config_request.py` |
| `UpdateQueueOutboundCallerConfigErrorBody` | `amazon_connect/errors/update_queue_outbound_caller_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_queue_outbound_email_config

- **Route**: `POST /queues/{InstanceId}/{QueueId}/outbound-email-config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_queue_outbound_email_config(instance_id: str, queue_id: str, *, body: QueuesOutboundEmailConfigRequest | QueuesOutboundEmailConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQueueOutboundEmailConfigErrorBody]`
- **Error**: `UpdateQueueOutboundEmailConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConditionalOperationFailedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesOutboundEmailConfigRequest` | `amazon_connect/models/queues_outbound_email_config_request.py` |
| `QueuesOutboundEmailConfigRequestDict` | `amazon_connect/models/queues_outbound_email_config_request.py` |
| `UpdateQueueOutboundEmailConfigErrorBody` | `amazon_connect/errors/update_queue_outbound_email_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConditionalOperationFailedException` | `amazon_connect/models/conditional_operation_failed_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_queue_status

- **Route**: `POST /queues/{InstanceId}/{QueueId}/status`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_queue_status(instance_id: str, queue_id: str, *, body: QueuesStatusRequest | QueuesStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `queue_id`
- **Params**: `instance_id` — path `InstanceId` · `queue_id` — path `QueueId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateQueueStatusErrorBody]`
- **Error**: `UpdateQueueStatusErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `QueuesStatusRequest` | `amazon_connect/models/queues_status_request.py` |
| `QueuesStatusRequestDict` | `amazon_connect/models/queues_status_request.py` |
| `UpdateQueueStatusErrorBody` | `amazon_connect/errors/update_queue_status_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_routing_profile_agent_availability_timer

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/agent-availability-timer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_routing_profile_agent_availability_timer(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesAgentAvailabilityTimerRequest | RoutingProfilesAgentAvailabilityTimerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRoutingProfileAgentAvailabilityTimerErrorBody]`
- **Error**: `UpdateRoutingProfileAgentAvailabilityTimerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesAgentAvailabilityTimerRequest` | `amazon_connect/models/routing_profiles_agent_availability_timer_request.py` |
| `RoutingProfilesAgentAvailabilityTimerRequestDict` | `amazon_connect/models/routing_profiles_agent_availability_timer_request.py` |
| `UpdateRoutingProfileAgentAvailabilityTimerErrorBody` | `amazon_connect/errors/update_routing_profile_agent_availability_timer_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_routing_profile_concurrency

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/concurrency`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_routing_profile_concurrency(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesConcurrencyRequest | RoutingProfilesConcurrencyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRoutingProfileConcurrencyErrorBody]`
- **Error**: `UpdateRoutingProfileConcurrencyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesConcurrencyRequest` | `amazon_connect/models/routing_profiles_concurrency_request.py` |
| `RoutingProfilesConcurrencyRequestDict` | `amazon_connect/models/routing_profiles_concurrency_request.py` |
| `UpdateRoutingProfileConcurrencyErrorBody` | `amazon_connect/errors/update_routing_profile_concurrency_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_routing_profile_default_outbound_queue

- **Route**: `POST /routing-profiles/{InstanceId}/{RoutingProfileId}/default-outbound-queue`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_routing_profile_default_outbound_queue(instance_id: str, routing_profile_id: str, *, body: RoutingProfilesDefaultOutboundQueueRequest | RoutingProfilesDefaultOutboundQueueRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `routing_profile_id`
- **Params**: `instance_id` — path `InstanceId` · `routing_profile_id` — path `RoutingProfileId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateRoutingProfileDefaultOutboundQueueErrorBody]`
- **Error**: `UpdateRoutingProfileDefaultOutboundQueueErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoutingProfilesDefaultOutboundQueueRequest` | `amazon_connect/models/routing_profiles_default_outbound_queue_request.py` |
| `RoutingProfilesDefaultOutboundQueueRequestDict` | `amazon_connect/models/routing_profiles_default_outbound_queue_request.py` |
| `UpdateRoutingProfileDefaultOutboundQueueErrorBody` | `amazon_connect/errors/update_routing_profile_default_outbound_queue_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_traffic_distribution

- **Route**: `PUT /traffic-distribution/{Id}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_traffic_distribution(id_: str, *, body: TrafficDistributionRequest | TrafficDistributionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateTrafficDistributionErrorBody]`
- **Error**: `UpdateTrafficDistributionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ResourceConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrafficDistributionRequest` | `amazon_connect/models/traffic_distribution_request.py` |
| `TrafficDistributionRequestDict` | `amazon_connect/models/traffic_distribution_request.py` |
| `UpdateTrafficDistributionErrorBody` | `amazon_connect/errors/update_traffic_distribution_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceConflictException` | `amazon_connect/models/resource_conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_user_hierarchy

- **Route**: `POST /users/{InstanceId}/{UserId}/hierarchy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_hierarchy(user_id: str, instance_id: str, *, body: UsersHierarchyRequest | UsersHierarchyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserHierarchyErrorBody]`
- **Error**: `UpdateUserHierarchyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersHierarchyRequest` | `amazon_connect/models/users_hierarchy_request.py` |
| `UsersHierarchyRequestDict` | `amazon_connect/models/users_hierarchy_request.py` |
| `UpdateUserHierarchyErrorBody` | `amazon_connect/errors/update_user_hierarchy_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_user_hierarchy_structure

- **Route**: `POST /user-hierarchy-structure/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_hierarchy_structure(instance_id: str, *, body: UserHierarchyStructureRequest | UserHierarchyStructureRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserHierarchyStructureErrorBody]`
- **Error**: `UpdateUserHierarchyStructureErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ResourceInUseExceptionAmazonConnectServiceOperationsApi` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UserHierarchyStructureRequest` | `amazon_connect/models/user_hierarchy_structure_request.py` |
| `UserHierarchyStructureRequestDict` | `amazon_connect/models/user_hierarchy_structure_request.py` |
| `UpdateUserHierarchyStructureErrorBody` | `amazon_connect/errors/update_user_hierarchy_structure_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ResourceInUseExceptionAmazonConnectServiceOperationsApi` | `amazon_connect/models/resource_in_use_exception_amazon_connect_service_operations_api.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_user_phone_config

- **Route**: `POST /users/{InstanceId}/{UserId}/phone-config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_phone_config(user_id: str, instance_id: str, *, body: UsersPhoneConfigRequest | UsersPhoneConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserPhoneConfigErrorBody]`
- **Error**: `UpdateUserPhoneConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersPhoneConfigRequest` | `amazon_connect/models/users_phone_config_request.py` |
| `UsersPhoneConfigRequestDict` | `amazon_connect/models/users_phone_config_request.py` |
| `UpdateUserPhoneConfigErrorBody` | `amazon_connect/errors/update_user_phone_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_user_proficiencies

- **Route**: `POST /users/{InstanceId}/{UserId}/proficiencies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user_proficiencies(instance_id: str, user_id: str, *, body: UsersProficienciesRequest | UsersProficienciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `user_id`
- **Params**: `instance_id` — path `InstanceId` · `user_id` — path `UserId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateUserProficienciesErrorBody]`
- **Error**: `UpdateUserProficienciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersProficienciesRequest` | `amazon_connect/models/users_proficiencies_request.py` |
| `UsersProficienciesRequestDict` | `amazon_connect/models/users_proficiencies_request.py` |
| `UpdateUserProficienciesErrorBody` | `amazon_connect/errors/update_user_proficiencies_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_workspace_theme

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/theme`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_workspace_theme(instance_id: str, workspace_id: str, *, body: WorkspacesThemeRequest | WorkspacesThemeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWorkspaceThemeErrorBody]`
- **Error**: `UpdateWorkspaceThemeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesThemeRequest` | `amazon_connect/models/workspaces_theme_request.py` |
| `WorkspacesThemeRequestDict` | `amazon_connect/models/workspaces_theme_request.py` |
| `UpdateWorkspaceThemeErrorBody` | `amazon_connect/errors/update_workspace_theme_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.operations.update_workspace_visibility

- **Route**: `POST /workspaces/{InstanceId}/{WorkspaceId}/visibility`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_workspace_visibility(instance_id: str, workspace_id: str, *, body: WorkspacesVisibilityRequest | WorkspacesVisibilityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `workspace_id`
- **Params**: `instance_id` — path `InstanceId` · `workspace_id` — path `WorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWorkspaceVisibilityErrorBody]`
- **Error**: `UpdateWorkspaceVisibilityErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspacesVisibilityRequest` | `amazon_connect/models/workspaces_visibility_request.py` |
| `WorkspacesVisibilityRequestDict` | `amazon_connect/models/workspaces_visibility_request.py` |
| `UpdateWorkspaceVisibilityErrorBody` | `amazon_connect/errors/update_workspace_visibility_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

