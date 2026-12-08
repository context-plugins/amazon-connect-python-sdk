<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contacts — operations

Accessor: `client.contacts` · Source: `amazon_connect/apis/contacts.py` · 43 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contacts.batch_put_contact

- **Route**: `PUT /contact/batch/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_put_contact(instance_id: str, *, body: ContactBatchRequest | ContactBatchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`
- **Params**: `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `BatchPutContactResponse`
- **Returns (raw)**: `ApiResult[BatchPutContactResponse, BatchPutContactErrorBody]`
- **Error**: `BatchPutContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactBatchRequest` | `amazon_connect/models/contact_batch_request.py` |
| `ContactBatchRequestDict` | `amazon_connect/models/contact_batch_request.py` |
| `BatchPutContactResponse` | `amazon_connect/models/batch_put_contact_response.py` |
| `BatchPutContactErrorBody` | `amazon_connect/errors/batch_put_contact_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.create_contact

- **Route**: `PUT /contact/create-contact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact(*, body: ContactCreateContactRequest | ContactCreateContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateContactResponse`
- **Returns (raw)**: `ApiResult[CreateContactResponse, CreateContactErrorBody]`
- **Error**: `CreateContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactCreateContactRequest` | `amazon_connect/models/contact_create_contact_request.py` |
| `ContactCreateContactRequestDict` | `amazon_connect/models/contact_create_contact_request.py` |
| `CreateContactResponse` | `amazon_connect/models/create_contact_response.py` |
| `CreateContactErrorBody` | `amazon_connect/errors/create_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.create_participant

- **Route**: `POST /contact/create-participant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_participant(*, body: ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateParticipantResponse`
- **Returns (raw)**: `ApiResult[CreateParticipantResponse, CreateParticipantErrorBody]`
- **Error**: `CreateParticipantErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactCreateParticipantRequest` | `amazon_connect/models/contact_create_participant_request.py` |
| `ContactCreateParticipantRequestDict` | `amazon_connect/models/contact_create_participant_request.py` |
| `CreateParticipantResponse` | `amazon_connect/models/create_participant_response.py` |
| `CreateParticipantErrorBody` | `amazon_connect/errors/create_participant_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.create_persistent_contact_association

- **Route**: `POST /contact/persistent-contact-association/{InstanceId}/{InitialContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_persistent_contact_association(instance_id: str, initial_contact_id: str, *, body: ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `initial_contact_id`
- **Params**: `instance_id` — path `InstanceId` · `initial_contact_id` — path `InitialContactId` · `body` — JSON body
- **Returns (parsed)**: `CreatePersistentContactAssociationResponse`
- **Returns (raw)**: `ApiResult[CreatePersistentContactAssociationResponse, CreatePersistentContactAssociationErrorBody]`
- **Error**: `CreatePersistentContactAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactPersistentContactAssociationRequest` | `amazon_connect/models/contact_persistent_contact_association_request.py` |
| `ContactPersistentContactAssociationRequestDict` | `amazon_connect/models/contact_persistent_contact_association_request.py` |
| `CreatePersistentContactAssociationResponse` | `amazon_connect/models/create_persistent_contact_association_response.py` |
| `CreatePersistentContactAssociationErrorBody` | `amazon_connect/errors/create_persistent_contact_association_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.delete_contact_data

- **Route**: `POST /contact/delete/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_data(instance_id: str, contact_id: str, *, body: ContactDeleteRequest | ContactDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactDataErrorBody]`
- **Error**: `DeleteContactDataErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ContactNotTerminatedException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactDeleteRequest` | `amazon_connect/models/contact_delete_request.py` |
| `ContactDeleteRequestDict` | `amazon_connect/models/contact_delete_request.py` |
| `DeleteContactDataErrorBody` | `amazon_connect/errors/delete_contact_data_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ContactNotTerminatedException` | `amazon_connect/models/contact_not_terminated_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.describe_contact

- **Route**: `GET /contacts/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_contact(instance_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId`
- **Returns (parsed)**: `DescribeContactResponse`
- **Returns (raw)**: `ApiResult[DescribeContactResponse, DescribeContactErrorBody]`
- **Error**: `DescribeContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeContactResponse` | `amazon_connect/models/describe_contact_response.py` |
| `DescribeContactErrorBody` | `amazon_connect/errors/describe_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.dismiss_user_contact

- **Route**: `POST /users/{InstanceId}/{UserId}/contact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def dismiss_user_contact(user_id: str, instance_id: str, *, body: UsersContactRequest | UsersContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `instance_id`
- **Params**: `user_id` — path `UserId` · `instance_id` — path `InstanceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DismissUserContactErrorBody]`
- **Error**: `DismissUserContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsersContactRequest` | `amazon_connect/models/users_contact_request.py` |
| `UsersContactRequestDict` | `amazon_connect/models/users_contact_request.py` |
| `DismissUserContactErrorBody` | `amazon_connect/errors/dismiss_user_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.get_contact_attributes

- **Route**: `GET /contact/attributes/{InstanceId}/{InitialContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_contact_attributes(instance_id: str, initial_contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `initial_contact_id`
- **Params**: `instance_id` — path `InstanceId` · `initial_contact_id` — path `InitialContactId`
- **Returns (parsed)**: `GetContactAttributesResponse`
- **Returns (raw)**: `ApiResult[GetContactAttributesResponse, GetContactAttributesErrorBody]`
- **Error**: `GetContactAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactAttributesResponse` | `amazon_connect/models/get_contact_attributes_response.py` |
| `GetContactAttributesErrorBody` | `amazon_connect/errors/get_contact_attributes_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.list_associated_contacts

- **Route**: `GET /contact/associated/{InstanceId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_associated_contacts(instance_id: str, contact_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — query `contactId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAssociatedContactsResponse`
- **Returns (raw)**: `ApiResult[ListAssociatedContactsResponse, ListAssociatedContactsErrorBody]`
- **Error**: `ListAssociatedContactsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAssociatedContactsResponse` | `amazon_connect/models/list_associated_contacts_response.py` |
| `ListAssociatedContactsErrorBody` | `amazon_connect/errors/list_associated_contacts_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.list_contact_references

- **Route**: `GET /contact/references/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_references(instance_id: str, contact_id: str, reference_types: list[ReferenceTypeOrStr], *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`, `reference_types`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `reference_types` — query `referenceTypes` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListContactReferencesResponse`
- **Returns (raw)**: `ApiResult[ListContactReferencesResponse, ListContactReferencesErrorBody]`
- **Error**: `ListContactReferencesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferenceTypeOrStr` | `amazon_connect/models/enums/reference_type.py` |
| `ListContactReferencesResponse` | `amazon_connect/models/list_contact_references_response.py` |
| `ListContactReferencesErrorBody` | `amazon_connect/errors/list_contact_references_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.list_realtime_contact_analysis_segments_v2

- **Route**: `POST /contact/list-real-time-analysis-segments-v2/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_realtime_contact_analysis_segments_v2(instance_id: str, contact_id: str, *, body: ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `ListRealtimeContactAnalysisSegmentsV2Response`
- **Returns (raw)**: `ApiResult[ListRealtimeContactAnalysisSegmentsV2Response, ListRealtimeContactAnalysisSegmentsV2ErrorBody]`
- **Error**: `ListRealtimeContactAnalysisSegmentsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `OutputTypeNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactListRealTimeAnalysisSegmentsV2Request` | `amazon_connect/models/contact_list_real_time_analysis_segments_v2_request.py` |
| `ContactListRealTimeAnalysisSegmentsV2RequestDict` | `amazon_connect/models/contact_list_real_time_analysis_segments_v2_request.py` |
| `ListRealtimeContactAnalysisSegmentsV2Response` | `amazon_connect/models/list_realtime_contact_analysis_segments_v2_response.py` |
| `ListRealtimeContactAnalysisSegmentsV2ErrorBody` | `amazon_connect/errors/list_realtime_contact_analysis_segments_v2_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `OutputTypeNotFoundException` | `amazon_connect/models/output_type_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.monitor_contact

- **Route**: `POST /contact/monitor`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def monitor_contact(*, body: ContactMonitorRequest | ContactMonitorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `MonitorContactResponse`
- **Returns (raw)**: `ApiResult[MonitorContactResponse, MonitorContactErrorBody]`
- **Error**: `MonitorContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactMonitorRequest` | `amazon_connect/models/contact_monitor_request.py` |
| `ContactMonitorRequestDict` | `amazon_connect/models/contact_monitor_request.py` |
| `MonitorContactResponse` | `amazon_connect/models/monitor_contact_response.py` |
| `MonitorContactErrorBody` | `amazon_connect/errors/monitor_contact_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.pause_contact

- **Route**: `POST /contact/pause`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def pause_contact(*, body: ContactPauseRequest | ContactPauseRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PauseContactErrorBody]`
- **Error**: `PauseContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactPauseRequest` | `amazon_connect/models/contact_pause_request.py` |
| `ContactPauseRequestDict` | `amazon_connect/models/contact_pause_request.py` |
| `PauseContactErrorBody` | `amazon_connect/errors/pause_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.resume_contact

- **Route**: `POST /contact/resume`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resume_contact(*, body: ContactResumeRequest | ContactResumeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ResumeContactErrorBody]`
- **Error**: `ResumeContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactResumeRequest` | `amazon_connect/models/contact_resume_request.py` |
| `ContactResumeRequestDict` | `amazon_connect/models/contact_resume_request.py` |
| `ResumeContactErrorBody` | `amazon_connect/errors/resume_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.resume_contact_recording

- **Route**: `POST /contact/resume-recording`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resume_contact_recording(*, body: ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ResumeContactRecordingErrorBody]`
- **Error**: `ResumeContactRecordingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactResumeRecordingRequest` | `amazon_connect/models/contact_resume_recording_request.py` |
| `ContactResumeRecordingRequestDict` | `amazon_connect/models/contact_resume_recording_request.py` |
| `ResumeContactRecordingErrorBody` | `amazon_connect/errors/resume_contact_recording_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.search_contacts

- **Route**: `POST /search-contacts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_contacts(*, body: SearchContactsRequest | SearchContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchContactsResponse`
- **Returns (raw)**: `ApiResult[SearchContactsResponse, SearchContactsErrorBody]`
- **Error**: `SearchContactsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchContactsRequest` | `amazon_connect/models/search_contacts_request.py` |
| `SearchContactsRequestDict` | `amazon_connect/models/search_contacts_request.py` |
| `SearchContactsResponse` | `amazon_connect/models/search_contacts_response.py` |
| `SearchContactsErrorBody` | `amazon_connect/errors/search_contacts_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_assistant_contact

- **Route**: `PUT /contact/assistant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_assistant_contact(*, body: ContactAssistantRequest | ContactAssistantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartAssistantContactResponse`
- **Returns (raw)**: `ApiResult[StartAssistantContactResponse, StartAssistantContactErrorBody]`
- **Error**: `StartAssistantContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactAssistantRequest` | `amazon_connect/models/contact_assistant_request.py` |
| `ContactAssistantRequestDict` | `amazon_connect/models/contact_assistant_request.py` |
| `StartAssistantContactResponse` | `amazon_connect/models/start_assistant_contact_response.py` |
| `StartAssistantContactErrorBody` | `amazon_connect/errors/start_assistant_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_chat_contact

- **Route**: `PUT /contact/chat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_chat_contact(*, body: ContactChatRequest | ContactChatRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartChatContactResponse`
- **Returns (raw)**: `ApiResult[StartChatContactResponse, StartChatContactErrorBody]`
- **Error**: `StartChatContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactChatRequest` | `amazon_connect/models/contact_chat_request.py` |
| `ContactChatRequestDict` | `amazon_connect/models/contact_chat_request.py` |
| `StartChatContactResponse` | `amazon_connect/models/start_chat_contact_response.py` |
| `StartChatContactErrorBody` | `amazon_connect/errors/start_chat_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_contact_conversational_analytics_job

- **Route**: `POST /contact/start-conversational-analytics-job/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_contact_conversational_analytics_job(instance_id: str, contact_id: str, *, body: ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `StartContactConversationalAnalyticsJobResponse`
- **Returns (raw)**: `ApiResult[StartContactConversationalAnalyticsJobResponse, StartContactConversationalAnalyticsJobErrorBody]`
- **Error**: `StartContactConversationalAnalyticsJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStartConversationalAnalyticsJobRequest` | `amazon_connect/models/contact_start_conversational_analytics_job_request.py` |
| `ContactStartConversationalAnalyticsJobRequestDict` | `amazon_connect/models/contact_start_conversational_analytics_job_request.py` |
| `StartContactConversationalAnalyticsJobResponse` | `amazon_connect/models/start_contact_conversational_analytics_job_response.py` |
| `StartContactConversationalAnalyticsJobErrorBody` | `amazon_connect/errors/start_contact_conversational_analytics_job_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_contact_media_processing

- **Route**: `POST /contact/start-contact-media-processing`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_contact_media_processing(*, body: ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartContactMediaProcessingErrorBody]`
- **Error**: `StartContactMediaProcessingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStartContactMediaProcessingRequest` | `amazon_connect/models/contact_start_contact_media_processing_request.py` |
| `ContactStartContactMediaProcessingRequestDict` | `amazon_connect/models/contact_start_contact_media_processing_request.py` |
| `StartContactMediaProcessingErrorBody` | `amazon_connect/errors/start_contact_media_processing_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_contact_recording

- **Route**: `POST /contact/start-recording`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_contact_recording(*, body: ContactStartRecordingRequest | ContactStartRecordingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartContactRecordingErrorBody]`
- **Error**: `StartContactRecordingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStartRecordingRequest` | `amazon_connect/models/contact_start_recording_request.py` |
| `ContactStartRecordingRequestDict` | `amazon_connect/models/contact_start_recording_request.py` |
| `StartContactRecordingErrorBody` | `amazon_connect/errors/start_contact_recording_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_contact_streaming

- **Route**: `POST /contact/start-streaming`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_contact_streaming(*, body: ContactStartStreamingRequest | ContactStartStreamingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartContactStreamingResponse`
- **Returns (raw)**: `ApiResult[StartContactStreamingResponse, StartContactStreamingErrorBody]`
- **Error**: `StartContactStreamingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStartStreamingRequest` | `amazon_connect/models/contact_start_streaming_request.py` |
| `ContactStartStreamingRequestDict` | `amazon_connect/models/contact_start_streaming_request.py` |
| `StartContactStreamingResponse` | `amazon_connect/models/start_contact_streaming_response.py` |
| `StartContactStreamingErrorBody` | `amazon_connect/errors/start_contact_streaming_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_email_contact

- **Route**: `PUT /contact/email`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_email_contact(*, body: ContactEmailRequest | ContactEmailRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartEmailContactResponse`
- **Returns (raw)**: `ApiResult[StartEmailContactResponse, StartEmailContactErrorBody]`
- **Error**: `StartEmailContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactEmailRequest` | `amazon_connect/models/contact_email_request.py` |
| `ContactEmailRequestDict` | `amazon_connect/models/contact_email_request.py` |
| `StartEmailContactResponse` | `amazon_connect/models/start_email_contact_response.py` |
| `StartEmailContactErrorBody` | `amazon_connect/errors/start_email_contact_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_outbound_chat_contact

- **Route**: `PUT /contact/outbound-chat`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_outbound_chat_contact(*, body: ContactOutboundChatRequest | ContactOutboundChatRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartOutboundChatContactResponse`
- **Returns (raw)**: `ApiResult[StartOutboundChatContactResponse, StartOutboundChatContactErrorBody]`
- **Error**: `StartOutboundChatContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactOutboundChatRequest` | `amazon_connect/models/contact_outbound_chat_request.py` |
| `ContactOutboundChatRequestDict` | `amazon_connect/models/contact_outbound_chat_request.py` |
| `StartOutboundChatContactResponse` | `amazon_connect/models/start_outbound_chat_contact_response.py` |
| `StartOutboundChatContactErrorBody` | `amazon_connect/errors/start_outbound_chat_contact_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_outbound_email_contact

- **Route**: `PUT /contact/outbound-email`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_outbound_email_contact(*, body: ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartOutboundEmailContactResponse`
- **Returns (raw)**: `ApiResult[StartOutboundEmailContactResponse, StartOutboundEmailContactErrorBody]`
- **Error**: `StartOutboundEmailContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactOutboundEmailRequest` | `amazon_connect/models/contact_outbound_email_request.py` |
| `ContactOutboundEmailRequestDict` | `amazon_connect/models/contact_outbound_email_request.py` |
| `StartOutboundEmailContactResponse` | `amazon_connect/models/start_outbound_email_contact_response.py` |
| `StartOutboundEmailContactErrorBody` | `amazon_connect/errors/start_outbound_email_contact_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_outbound_voice_contact

- **Route**: `PUT /contact/outbound-voice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_outbound_voice_contact(*, body: ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartOutboundVoiceContactResponse`
- **Returns (raw)**: `ApiResult[StartOutboundVoiceContactResponse, StartOutboundVoiceContactErrorBody]`
- **Error**: `StartOutboundVoiceContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `DestinationNotAllowedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactOutboundVoiceRequest` | `amazon_connect/models/contact_outbound_voice_request.py` |
| `ContactOutboundVoiceRequestDict` | `amazon_connect/models/contact_outbound_voice_request.py` |
| `StartOutboundVoiceContactResponse` | `amazon_connect/models/start_outbound_voice_contact_response.py` |
| `StartOutboundVoiceContactErrorBody` | `amazon_connect/errors/start_outbound_voice_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `DestinationNotAllowedException` | `amazon_connect/models/destination_not_allowed_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_screen_sharing

- **Route**: `PUT /contact/screen-sharing`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_screen_sharing(*, body: ContactScreenSharingRequest | ContactScreenSharingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartScreenSharingErrorBody]`
- **Error**: `StartScreenSharingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactScreenSharingRequest` | `amazon_connect/models/contact_screen_sharing_request.py` |
| `ContactScreenSharingRequestDict` | `amazon_connect/models/contact_screen_sharing_request.py` |
| `StartScreenSharingErrorBody` | `amazon_connect/errors/start_screen_sharing_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_task_contact

- **Route**: `PUT /contact/task`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_task_contact(*, body: ContactTaskRequest | ContactTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartTaskContactResponse`
- **Returns (raw)**: `ApiResult[StartTaskContactResponse, StartTaskContactErrorBody]`
- **Error**: `StartTaskContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactTaskRequest` | `amazon_connect/models/contact_task_request.py` |
| `ContactTaskRequestDict` | `amazon_connect/models/contact_task_request.py` |
| `StartTaskContactResponse` | `amazon_connect/models/start_task_contact_response.py` |
| `StartTaskContactErrorBody` | `amazon_connect/errors/start_task_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.start_web_rtc_contact

- **Route**: `PUT /contact/webrtc`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_web_rtc_contact(*, body: ContactWebrtcRequest | ContactWebrtcRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartWebRtcContactResponse`
- **Returns (raw)**: `ApiResult[StartWebRtcContactResponse, StartWebRtcContactErrorBody]`
- **Error**: `StartWebRtcContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactWebrtcRequest` | `amazon_connect/models/contact_webrtc_request.py` |
| `ContactWebrtcRequestDict` | `amazon_connect/models/contact_webrtc_request.py` |
| `StartWebRtcContactResponse` | `amazon_connect/models/start_web_rtc_contact_response.py` |
| `StartWebRtcContactErrorBody` | `amazon_connect/errors/start_web_rtc_contact_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.stop_contact

- **Route**: `POST /contact/stop`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_contact(*, body: ContactStopRequest | ContactStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopContactErrorBody]`
- **Error**: `StopContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `ContactNotFoundException` [410] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStopRequest` | `amazon_connect/models/contact_stop_request.py` |
| `ContactStopRequestDict` | `amazon_connect/models/contact_stop_request.py` |
| `StopContactErrorBody` | `amazon_connect/errors/stop_contact_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ContactNotFoundException` | `amazon_connect/models/contact_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.stop_contact_media_processing

- **Route**: `POST /contact/stop-contact-media-processing`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_contact_media_processing(*, body: ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopContactMediaProcessingErrorBody]`
- **Error**: `StopContactMediaProcessingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStopContactMediaProcessingRequest` | `amazon_connect/models/contact_stop_contact_media_processing_request.py` |
| `ContactStopContactMediaProcessingRequestDict` | `amazon_connect/models/contact_stop_contact_media_processing_request.py` |
| `StopContactMediaProcessingErrorBody` | `amazon_connect/errors/stop_contact_media_processing_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.stop_contact_recording

- **Route**: `POST /contact/stop-recording`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_contact_recording(*, body: ContactStopRecordingRequest | ContactStopRecordingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopContactRecordingErrorBody]`
- **Error**: `StopContactRecordingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStopRecordingRequest` | `amazon_connect/models/contact_stop_recording_request.py` |
| `ContactStopRecordingRequestDict` | `amazon_connect/models/contact_stop_recording_request.py` |
| `StopContactRecordingErrorBody` | `amazon_connect/errors/stop_contact_recording_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.stop_contact_streaming

- **Route**: `POST /contact/stop-streaming`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_contact_streaming(*, body: ContactStopStreamingRequest | ContactStopStreamingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopContactStreamingErrorBody]`
- **Error**: `StopContactStreamingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactStopStreamingRequest` | `amazon_connect/models/contact_stop_streaming_request.py` |
| `ContactStopStreamingRequestDict` | `amazon_connect/models/contact_stop_streaming_request.py` |
| `StopContactStreamingErrorBody` | `amazon_connect/errors/stop_contact_streaming_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.suspend_contact_recording

- **Route**: `POST /contact/suspend-recording`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def suspend_contact_recording(*, body: ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SuspendContactRecordingErrorBody]`
- **Error**: `SuspendContactRecordingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactSuspendRecordingRequest` | `amazon_connect/models/contact_suspend_recording_request.py` |
| `ContactSuspendRecordingRequestDict` | `amazon_connect/models/contact_suspend_recording_request.py` |
| `SuspendContactRecordingErrorBody` | `amazon_connect/errors/suspend_contact_recording_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.tag_contact

- **Route**: `POST /contact/tags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_contact(*, body: ContactTagsRequest | ContactTagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagContactErrorBody]`
- **Error**: `TagContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactTagsRequest` | `amazon_connect/models/contact_tags_request.py` |
| `ContactTagsRequestDict` | `amazon_connect/models/contact_tags_request.py` |
| `TagContactErrorBody` | `amazon_connect/errors/tag_contact_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.transfer_contact

- **Route**: `POST /contact/transfer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def transfer_contact(*, body: ContactTransferRequest | ContactTransferRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TransferContactResponse`
- **Returns (raw)**: `ApiResult[TransferContactResponse, TransferContactErrorBody]`
- **Error**: `TransferContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `IdempotencyException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactTransferRequest` | `amazon_connect/models/contact_transfer_request.py` |
| `ContactTransferRequestDict` | `amazon_connect/models/contact_transfer_request.py` |
| `TransferContactResponse` | `amazon_connect/models/transfer_contact_response.py` |
| `TransferContactErrorBody` | `amazon_connect/errors/transfer_contact_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `IdempotencyException` | `amazon_connect/models/idempotency_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.untag_contact

- **Route**: `DELETE /contact/tags/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_contact(contact_id: str, instance_id: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `instance_id`, `tag_keys`
- **Params**: `contact_id` — path `ContactId` · `instance_id` — path `InstanceId` · `tag_keys` — query `TagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagContactErrorBody]`
- **Error**: `UntagContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagContactErrorBody` | `amazon_connect/errors/untag_contact_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.update_contact

- **Route**: `POST /contacts/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact(instance_id: str, contact_id: str, *, body: ContactsRequest | ContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactErrorBody]`
- **Error**: `UpdateContactErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsRequest` | `amazon_connect/models/contacts_request.py` |
| `ContactsRequestDict` | `amazon_connect/models/contacts_request.py` |
| `UpdateContactErrorBody` | `amazon_connect/errors/update_contact_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.update_contact_attributes

- **Route**: `POST /contact/attributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_attributes(*, body: ContactAttributesRequest | ContactAttributesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactAttributesErrorBody]`
- **Error**: `UpdateContactAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidActiveRegionException` [400] · `ResourceNotFoundException` [404] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactAttributesRequest` | `amazon_connect/models/contact_attributes_request.py` |
| `ContactAttributesRequestDict` | `amazon_connect/models/contact_attributes_request.py` |
| `UpdateContactAttributesErrorBody` | `amazon_connect/errors/update_contact_attributes_error.py` |
| `InvalidActiveRegionException` | `amazon_connect/models/invalid_active_region_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.update_contact_schedule

- **Route**: `POST /contact/schedule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_schedule(*, body: ContactScheduleRequest | ContactScheduleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactScheduleErrorBody]`
- **Error**: `UpdateContactScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactScheduleRequest` | `amazon_connect/models/contact_schedule_request.py` |
| `ContactScheduleRequestDict` | `amazon_connect/models/contact_schedule_request.py` |
| `UpdateContactScheduleErrorBody` | `amazon_connect/errors/update_contact_schedule_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.update_contact_task_template

- **Route**: `POST /contact/task-template`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_task_template(*, body: ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactTaskTemplateErrorBody]`
- **Error**: `UpdateContactTaskTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `LimitExceededException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactTaskTemplateRequest` | `amazon_connect/models/contact_task_template_request.py` |
| `ContactTaskTemplateRequestDict` | `amazon_connect/models/contact_task_template_request.py` |
| `UpdateContactTaskTemplateErrorBody` | `amazon_connect/errors/update_contact_task_template_error.py` |
| `InvalidRequestException` | `amazon_connect/models/invalid_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_connect/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_connect/models/limit_exceeded_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.update_participant_authentication

- **Route**: `POST /contact/update-participant-authentication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_participant_authentication(*, body: ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateParticipantAuthenticationErrorBody]`
- **Error**: `UpdateParticipantAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactUpdateParticipantAuthenticationRequest` | `amazon_connect/models/contact_update_participant_authentication_request.py` |
| `ContactUpdateParticipantAuthenticationRequestDict` | `amazon_connect/models/contact_update_participant_authentication_request.py` |
| `UpdateParticipantAuthenticationErrorBody` | `amazon_connect/errors/update_participant_authentication_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ConflictException` | `amazon_connect/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

### client.contacts.update_participant_role_config

- **Route**: `PUT /contact/participant-role-config/{InstanceId}/{ContactId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_participant_role_config(instance_id: str, contact_id: str, *, body: ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `instance_id`, `contact_id`
- **Params**: `instance_id` — path `InstanceId` · `contact_id` — path `ContactId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateParticipantRoleConfigErrorBody]`
- **Error**: `UpdateParticipantRoleConfigErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidParameterException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContactParticipantRoleConfigRequest` | `amazon_connect/models/contact_participant_role_config_request.py` |
| `ContactParticipantRoleConfigRequestDict` | `amazon_connect/models/contact_participant_role_config_request.py` |
| `UpdateParticipantRoleConfigErrorBody` | `amazon_connect/errors/update_participant_role_config_error.py` |
| `InvalidParameterException` | `amazon_connect/models/invalid_parameter_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_connect/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `InternalServiceException` | `amazon_connect/models/internal_service_exception.py` |

