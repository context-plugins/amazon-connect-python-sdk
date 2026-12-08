<!-- Generated file — do not edit; regenerated with the SDK. -->

# Participant — operations

Accessor: `client.participant` · Source: `amazon_connect/apis/participant.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.participant.cancel_participant_authentication

- **Route**: `POST /participant/cancel-authentication`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def cancel_participant_authentication(x_amz_bearer: str, *, body: ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelParticipantAuthenticationErrorBody]`
- **Error**: `CancelParticipantAuthenticationErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantCancelAuthenticationRequest` | `amazon_connect/models/participant_cancel_authentication_request.py` |
| `ParticipantCancelAuthenticationRequestDict` | `amazon_connect/models/participant_cancel_authentication_request.py` |
| `CancelParticipantAuthenticationErrorBody` | `amazon_connect/errors/cancel_participant_authentication_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.complete_attachment_upload

- **Route**: `POST /participant/complete-attachment-upload`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def complete_attachment_upload(x_amz_bearer: str, *, body: ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompleteAttachmentUploadErrorBody]`
- **Error**: `CompleteAttachmentUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectServiceQuotaExceededException` [402] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectConflictException` [409] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantCompleteAttachmentUploadRequest` | `amazon_connect/models/participant_complete_attachment_upload_request.py` |
| `ParticipantCompleteAttachmentUploadRequestDict` | `amazon_connect/models/participant_complete_attachment_upload_request.py` |
| `CompleteAttachmentUploadErrorBody` | `amazon_connect/errors/complete_attachment_upload_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectServiceQuotaExceededException` | `amazon_connect/models/participant_connect_service_quota_exceeded_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectConflictException` | `amazon_connect/models/participant_connect_conflict_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.create_participant_connection

- **Route**: `POST /participant/connection`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def create_participant_connection(x_amz_bearer: str, *, body: ParticipantConnectionRequest | ParticipantConnectionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `CreateParticipantConnectionResponse`
- **Returns (raw)**: `ApiResult[CreateParticipantConnectionResponse, CreateParticipantConnectionErrorBody]`
- **Error**: `CreateParticipantConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantConnectionRequest` | `amazon_connect/models/participant_connection_request.py` |
| `ParticipantConnectionRequestDict` | `amazon_connect/models/participant_connection_request.py` |
| `CreateParticipantConnectionResponse` | `amazon_connect/models/create_participant_connection_response.py` |
| `CreateParticipantConnectionErrorBody` | `amazon_connect/errors/create_participant_connection_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.describe_view

- **Route**: `GET /participant/views/{ViewToken}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def describe_view(view_token: str, x_amz_bearer: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `view_token`, `x_amz_bearer`
- **Params**: `view_token` — path `ViewToken` · `x_amz_bearer` — header `X-Amz-Bearer`
- **Returns (parsed)**: `DescribeViewResponse`
- **Returns (raw)**: `ApiResult[DescribeViewResponse, DescribeViewErrorBody]`
- **Error**: `DescribeViewErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectResourceNotFoundException` [404] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeViewResponse` | `amazon_connect/models/describe_view_response.py` |
| `DescribeViewErrorBody` | `amazon_connect/errors/describe_view_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectResourceNotFoundException` | `amazon_connect/models/participant_connect_resource_not_found_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.disconnect_participant

- **Route**: `POST /participant/disconnect`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def disconnect_participant(x_amz_bearer: str, *, body: ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisconnectParticipantErrorBody]`
- **Error**: `DisconnectParticipantErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantDisconnectRequest` | `amazon_connect/models/participant_disconnect_request.py` |
| `ParticipantDisconnectRequestDict` | `amazon_connect/models/participant_disconnect_request.py` |
| `DisconnectParticipantErrorBody` | `amazon_connect/errors/disconnect_participant_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.get_attachment

- **Route**: `POST /participant/attachment`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def get_attachment(x_amz_bearer: str, *, body: ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `GetAttachmentResponse`
- **Returns (raw)**: `ApiResult[GetAttachmentResponse, GetAttachmentErrorBody]`
- **Error**: `GetAttachmentErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantAttachmentRequest` | `amazon_connect/models/participant_attachment_request.py` |
| `ParticipantAttachmentRequestDict` | `amazon_connect/models/participant_attachment_request.py` |
| `GetAttachmentResponse` | `amazon_connect/models/get_attachment_response.py` |
| `GetAttachmentErrorBody` | `amazon_connect/errors/get_attachment_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.get_authentication_url

- **Route**: `POST /participant/authentication-url`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def get_authentication_url(x_amz_bearer: str, *, body: ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `GetAuthenticationUrlResponse`
- **Returns (raw)**: `ApiResult[GetAuthenticationUrlResponse, GetAuthenticationUrlErrorBody]`
- **Error**: `GetAuthenticationUrlErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantAuthenticationUrlRequest` | `amazon_connect/models/participant_authentication_url_request.py` |
| `ParticipantAuthenticationUrlRequestDict` | `amazon_connect/models/participant_authentication_url_request.py` |
| `GetAuthenticationUrlResponse` | `amazon_connect/models/get_authentication_url_response.py` |
| `GetAuthenticationUrlErrorBody` | `amazon_connect/errors/get_authentication_url_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.get_transcript

- **Route**: `POST /participant/transcript`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def get_transcript(x_amz_bearer: str, *, body: ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `GetTranscriptResponse`
- **Returns (raw)**: `ApiResult[GetTranscriptResponse, GetTranscriptErrorBody]`
- **Error**: `GetTranscriptErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantTranscriptRequest` | `amazon_connect/models/participant_transcript_request.py` |
| `ParticipantTranscriptRequestDict` | `amazon_connect/models/participant_transcript_request.py` |
| `GetTranscriptResponse` | `amazon_connect/models/get_transcript_response.py` |
| `GetTranscriptErrorBody` | `amazon_connect/errors/get_transcript_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.send_event

- **Route**: `POST /participant/event`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def send_event(x_amz_bearer: str, *, body: ParticipantEventRequest | ParticipantEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `SendEventResponse`
- **Returns (raw)**: `ApiResult[SendEventResponse, SendEventErrorBody]`
- **Error**: `SendEventErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectConflictException` [409] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantEventRequest` | `amazon_connect/models/participant_event_request.py` |
| `ParticipantEventRequestDict` | `amazon_connect/models/participant_event_request.py` |
| `SendEventResponse` | `amazon_connect/models/send_event_response.py` |
| `SendEventErrorBody` | `amazon_connect/errors/send_event_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectConflictException` | `amazon_connect/models/participant_connect_conflict_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.send_message

- **Route**: `POST /participant/message`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def send_message(x_amz_bearer: str, *, body: ParticipantMessageRequest | ParticipantMessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `SendMessageResponse`
- **Returns (raw)**: `ApiResult[SendMessageResponse, SendMessageErrorBody]`
- **Error**: `SendMessageErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantMessageRequest` | `amazon_connect/models/participant_message_request.py` |
| `ParticipantMessageRequestDict` | `amazon_connect/models/participant_message_request.py` |
| `SendMessageResponse` | `amazon_connect/models/send_message_response.py` |
| `SendMessageErrorBody` | `amazon_connect/errors/send_message_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

### client.participant.start_attachment_upload

- **Route**: `POST /participant/start-attachment-upload`
- **Auth**: `sigv4`
- **Server**: `default_amazon_connect_service_participant_api`
- **Signature**: `def start_attachment_upload(x_amz_bearer: str, *, body: ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_bearer`
- **Params**: `x_amz_bearer` — header `X-Amz-Bearer` · `body` — JSON body
- **Returns (parsed)**: `StartAttachmentUploadResponse`
- **Returns (raw)**: `ApiResult[StartAttachmentUploadResponse, StartAttachmentUploadErrorBody]`
- **Error**: `StartAttachmentUploadErrorBody` — **Case A (typed)**
- **Error arms**: `ParticipantConnectValidationException` [400] · `ParticipantConnectServiceQuotaExceededException` [402] · `ParticipantConnectAccessDeniedException` [403] · `ParticipantConnectThrottlingException` [429] · `ParticipantConnectInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ParticipantStartAttachmentUploadRequest` | `amazon_connect/models/participant_start_attachment_upload_request.py` |
| `ParticipantStartAttachmentUploadRequestDict` | `amazon_connect/models/participant_start_attachment_upload_request.py` |
| `StartAttachmentUploadResponse` | `amazon_connect/models/start_attachment_upload_response.py` |
| `StartAttachmentUploadErrorBody` | `amazon_connect/errors/start_attachment_upload_error.py` |
| `ParticipantConnectValidationException` | `amazon_connect/models/participant_connect_validation_exception.py` |
| `ParticipantConnectServiceQuotaExceededException` | `amazon_connect/models/participant_connect_service_quota_exceeded_exception.py` |
| `ParticipantConnectAccessDeniedException` | `amazon_connect/models/participant_connect_access_denied_exception.py` |
| `ParticipantConnectThrottlingException` | `amazon_connect/models/participant_connect_throttling_exception.py` |
| `ParticipantConnectInternalServerException` | `amazon_connect/models/participant_connect_internal_server_exception.py` |

