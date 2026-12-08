from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_participant_authentication_error import (
    CancelParticipantAuthenticationErrorBody,
    cancel_participant_authentication_error_mapper,
)
from ..errors.complete_attachment_upload_error import (
    CompleteAttachmentUploadErrorBody,
    complete_attachment_upload_error_mapper,
)
from ..errors.create_participant_connection_error import (
    CreateParticipantConnectionErrorBody,
    create_participant_connection_error_mapper,
)
from ..errors.describe_view_error import DescribeViewErrorBody, describe_view_error_mapper
from ..errors.disconnect_participant_error import DisconnectParticipantErrorBody, disconnect_participant_error_mapper
from ..errors.get_attachment_error import GetAttachmentErrorBody, get_attachment_error_mapper
from ..errors.get_authentication_url_error import GetAuthenticationUrlErrorBody, get_authentication_url_error_mapper
from ..errors.get_transcript_error import GetTranscriptErrorBody, get_transcript_error_mapper
from ..errors.send_event_error import SendEventErrorBody, send_event_error_mapper
from ..errors.send_message_error import SendMessageErrorBody, send_message_error_mapper
from ..errors.start_attachment_upload_error import StartAttachmentUploadErrorBody, start_attachment_upload_error_mapper
from ..models.create_participant_connection_response import CreateParticipantConnectionResponse
from ..models.describe_view_response import DescribeViewResponse
from ..models.get_attachment_response import GetAttachmentResponse
from ..models.get_authentication_url_response import GetAuthenticationUrlResponse
from ..models.get_transcript_response import GetTranscriptResponse
from ..models.participant_attachment_request import ParticipantAttachmentRequest, ParticipantAttachmentRequestDict
from ..models.participant_authentication_url_request import (
    ParticipantAuthenticationUrlRequest,
    ParticipantAuthenticationUrlRequestDict,
)
from ..models.participant_cancel_authentication_request import (
    ParticipantCancelAuthenticationRequest,
    ParticipantCancelAuthenticationRequestDict,
)
from ..models.participant_complete_attachment_upload_request import (
    ParticipantCompleteAttachmentUploadRequest,
    ParticipantCompleteAttachmentUploadRequestDict,
)
from ..models.participant_connection_request import ParticipantConnectionRequest, ParticipantConnectionRequestDict
from ..models.participant_disconnect_request import ParticipantDisconnectRequest, ParticipantDisconnectRequestDict
from ..models.participant_event_request import ParticipantEventRequest, ParticipantEventRequestDict
from ..models.participant_message_request import ParticipantMessageRequest, ParticipantMessageRequestDict
from ..models.participant_start_attachment_upload_request import (
    ParticipantStartAttachmentUploadRequest,
    ParticipantStartAttachmentUploadRequestDict,
)
from ..models.participant_transcript_request import ParticipantTranscriptRequest, ParticipantTranscriptRequestDict
from ..models.send_event_response import SendEventResponse
from ..models.send_message_response import SendMessageResponse
from ..models.start_attachment_upload_response import StartAttachmentUploadResponse
from ..server.server import Server


class Participant:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ParticipantWithRawResponse(client, server, auth)

    def cancel_participant_authentication(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Cancels the authentication session. The opted out branch of the Authenticate Customer flow block will be
        taken. The current supported channel is chat. This API is not supported for Apple Messages for Business,
        WhatsApp, or SMS chats. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon
        Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_participant_authentication(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    def complete_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Allows you to confirm that the attachment has been uploaded using the pre-signed URL provided in
        StartAttachmentUpload API. A conflict exception is thrown when an attachment with that identifier is already
        being uploaded. For security recommendations, see Connect Customer Chat security best practices. ConnectionToken
        is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not
        use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectServiceQuotaExceededException | ParticipantConnectAccessDeniedException |
                ParticipantConnectConflictException | ParticipantConnectThrottlingException |
                ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.complete_attachment_upload(x_amz_bearer, body=body, request_options=request_options)
        )

    def create_participant_connection(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantConnectionRequest | ParticipantConnectionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateParticipantConnectionResponse:
        """Creates the participant's connection. For security recommendations, see Connect Customer Chat security best
        practices. For WebRTC security recommendations, see Connect Customer WebRTC security best practices.
        ParticipantToken is used for invoking this API instead of ConnectionToken. The participant token is valid for
        the lifetime of the participant – until they are part of a contact. For WebRTC participants, if they leave or
        are disconnected for 60 seconds, a new participant needs to be created using the CreateParticipant API. For
        WEBSOCKET Type: The response URL for has a connect expiry timeout of 100s. Clients must manually connect to the
        returned websocket URL and subscribe to the desired topic. For chat, you need to publish the following on the
        established websocket connection: {"topic":"aws/subscribe","content":{"topics":["aws/chat"]}} Upon websocket URL
        expiry, as specified in the response ConnectionExpiry parameter, clients need to call this API again to obtain a
        new websocket URL and perform the same steps as before. The expiry time for the connection token is different
        than the ChatDurationInMinutes. Expiry time for the connection token is 1 day. For WEBRTC_CONNECTION Type

        Args:
            x_amz_bearer: This is a header parameter. The ParticipantToken as obtained from StartChatContact API
                response.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_participant_connection(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    def describe_view(
        self, view_token: str, x_amz_bearer: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeViewResponse:
        """Retrieves the view for the specified view token. For security recommendations, see Connect Customer Chat
        security best practices.

        Args:
            view_token: An encrypted token originating from the interactive message of a ShowView block operation.
                Represents the desired view.
            x_amz_bearer: The connection token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectAccessDeniedException | ParticipantConnectResourceNotFoundException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_view(view_token, x_amz_bearer, request_options=request_options))

    def disconnect_participant(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects a participant. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disconnect_participant(x_amz_bearer, body=body, request_options=request_options)
        )

    def get_attachment(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAttachmentResponse:
        """Provides a pre-signed URL for download of a completed attachment. This is an asynchronous API for use with
        active contacts. For security recommendations, see Connect Customer Chat security best practices. The
        participant role CUSTOM_BOT is not permitted to access attachments customers may upload. An
        AccessDeniedException can indicate that the participant may be a CUSTOM_BOT, and it doesn't have access to
        attachments. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect
        Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_attachment(x_amz_bearer, body=body, request_options=request_options))

    def get_authentication_url(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAuthenticationUrlResponse:
        """Retrieves the AuthenticationUrl for the current authentication session for the AuthenticateCustomer flow
        block. For security recommendations, see Connect Customer Chat security best practices. This API can only be
        called within one minute of receiving the authenticationInitiated event. The current supported channel is chat.
        This API is not supported for Apple Messages for Business, WhatsApp, or SMS chats. ConnectionToken is used for
        invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature
        Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_authentication_url(x_amz_bearer, body=body, request_options=request_options)
        )

    def get_transcript(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTranscriptResponse:
        """Retrieves a transcript of the session, including details about any attachments. For information about
        accessing past chat contact transcripts for a persistent chat, see Enable persistent chat. For security
        recommendations, see Connect Customer Chat security best practices. If you have a process that consumes events
        in the transcript of an chat that has ended, note that chat transcripts contain the following event content
        types if the event has occurred during the chat session:
        application/vnd.amazonaws.connect.event.participant.invited
        application/vnd.amazonaws.connect.event.participant.joined
        application/vnd.amazonaws.connect.event.participant.left application/vnd.amazonaws.connect.event.chat.ended
        application/vnd.amazonaws.connect.event.transfer.succeeded
        application/vnd.amazonaws.connect.event.transfer.failed ConnectionToken is used for invoking this API instead of
        ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_transcript(x_amz_bearer, body=body, request_options=request_options))

    def send_event(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantEventRequest | ParticipantEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendEventResponse:
        """The application/vnd.amazonaws.connect.event.connection.acknowledged ContentType is no longer maintained since
        December 31, 2024. This event has been migrated to the CreateParticipantConnection API using the
        ConnectParticipant field. Sends an event. Message receipts are not supported when there are more than two active
        participants in the chat. Using the SendEvent API for message receipts when a supervisor is barged-in will
        result in a conflict exception. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectAccessDeniedException | ParticipantConnectConflictException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.send_event(x_amz_bearer, body=body, request_options=request_options))

    def send_message(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantMessageRequest | ParticipantMessageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendMessageResponse:
        """Sends a message. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.send_message(x_amz_bearer, body=body, request_options=request_options))

    def start_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAttachmentUploadResponse:
        """Provides a pre-signed Amazon S3 URL in response for uploading the file directly to S3. For security
        recommendations, see Connect Customer Chat security best practices. ConnectionToken is used for invoking this
        API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4
        authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectServiceQuotaExceededException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_attachment_upload(x_amz_bearer, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ParticipantWithRawResponse:
        return self._with_raw_response


class AsyncParticipant:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncParticipantWithRawResponse(client, server, auth)

    async def cancel_participant_authentication(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Cancels the authentication session. The opted out branch of the Authenticate Customer flow block will be
        taken. The current supported channel is chat. This API is not supported for Apple Messages for Business,
        WhatsApp, or SMS chats. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon
        Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_participant_authentication(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    async def complete_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Allows you to confirm that the attachment has been uploaded using the pre-signed URL provided in
        StartAttachmentUpload API. A conflict exception is thrown when an attachment with that identifier is already
        being uploaded. For security recommendations, see Connect Customer Chat security best practices. ConnectionToken
        is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not
        use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectServiceQuotaExceededException | ParticipantConnectAccessDeniedException |
                ParticipantConnectConflictException | ParticipantConnectThrottlingException |
                ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.complete_attachment_upload(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    async def create_participant_connection(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantConnectionRequest | ParticipantConnectionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateParticipantConnectionResponse:
        """Creates the participant's connection. For security recommendations, see Connect Customer Chat security best
        practices. For WebRTC security recommendations, see Connect Customer WebRTC security best practices.
        ParticipantToken is used for invoking this API instead of ConnectionToken. The participant token is valid for
        the lifetime of the participant – until they are part of a contact. For WebRTC participants, if they leave or
        are disconnected for 60 seconds, a new participant needs to be created using the CreateParticipant API. For
        WEBSOCKET Type: The response URL for has a connect expiry timeout of 100s. Clients must manually connect to the
        returned websocket URL and subscribe to the desired topic. For chat, you need to publish the following on the
        established websocket connection: {"topic":"aws/subscribe","content":{"topics":["aws/chat"]}} Upon websocket URL
        expiry, as specified in the response ConnectionExpiry parameter, clients need to call this API again to obtain a
        new websocket URL and perform the same steps as before. The expiry time for the connection token is different
        than the ChatDurationInMinutes. Expiry time for the connection token is 1 day. For WEBRTC_CONNECTION Type

        Args:
            x_amz_bearer: This is a header parameter. The ParticipantToken as obtained from StartChatContact API
                response.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_participant_connection(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    async def describe_view(
        self, view_token: str, x_amz_bearer: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeViewResponse:
        """Retrieves the view for the specified view token. For security recommendations, see Connect Customer Chat
        security best practices.

        Args:
            view_token: An encrypted token originating from the interactive message of a ShowView block operation.
                Represents the desired view.
            x_amz_bearer: The connection token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectAccessDeniedException | ParticipantConnectResourceNotFoundException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_view(view_token, x_amz_bearer, request_options=request_options)
        )

    async def disconnect_participant(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disconnects a participant. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disconnect_participant(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    async def get_attachment(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAttachmentResponse:
        """Provides a pre-signed URL for download of a completed attachment. This is an asynchronous API for use with
        active contacts. For security recommendations, see Connect Customer Chat security best practices. The
        participant role CUSTOM_BOT is not permitted to access attachments customers may upload. An
        AccessDeniedException can indicate that the participant may be a CUSTOM_BOT, and it doesn't have access to
        attachments. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect
        Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_attachment(x_amz_bearer, body=body, request_options=request_options)
        )

    async def get_authentication_url(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAuthenticationUrlResponse:
        """Retrieves the AuthenticationUrl for the current authentication session for the AuthenticateCustomer flow
        block. For security recommendations, see Connect Customer Chat security best practices. This API can only be
        called within one minute of receiving the authenticationInitiated event. The current supported channel is chat.
        This API is not supported for Apple Messages for Business, WhatsApp, or SMS chats. ConnectionToken is used for
        invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature
        Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_authentication_url(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    async def get_transcript(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTranscriptResponse:
        """Retrieves a transcript of the session, including details about any attachments. For information about
        accessing past chat contact transcripts for a persistent chat, see Enable persistent chat. For security
        recommendations, see Connect Customer Chat security best practices. If you have a process that consumes events
        in the transcript of an chat that has ended, note that chat transcripts contain the following event content
        types if the event has occurred during the chat session:
        application/vnd.amazonaws.connect.event.participant.invited
        application/vnd.amazonaws.connect.event.participant.joined
        application/vnd.amazonaws.connect.event.participant.left application/vnd.amazonaws.connect.event.chat.ended
        application/vnd.amazonaws.connect.event.transfer.succeeded
        application/vnd.amazonaws.connect.event.transfer.failed ConnectionToken is used for invoking this API instead of
        ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_transcript(x_amz_bearer, body=body, request_options=request_options)
        )

    async def send_event(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantEventRequest | ParticipantEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendEventResponse:
        """The application/vnd.amazonaws.connect.event.connection.acknowledged ContentType is no longer maintained since
        December 31, 2024. This event has been migrated to the CreateParticipantConnection API using the
        ConnectParticipant field. Sends an event. Message receipts are not supported when there are more than two active
        participants in the chat. Using the SendEvent API for message receipts when a supervisor is barged-in will
        result in a conflict exception. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectAccessDeniedException | ParticipantConnectConflictException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_event(x_amz_bearer, body=body, request_options=request_options)
        )

    async def send_message(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantMessageRequest | ParticipantMessageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendMessageResponse:
        """Sends a message. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ParticipantConnectValidationException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_message(x_amz_bearer, body=body, request_options=request_options)
        )

    async def start_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAttachmentUploadResponse:
        """Provides a pre-signed Amazon S3 URL in response for uploading the file directly to S3. For security
        recommendations, see Connect Customer Chat security best practices. ConnectionToken is used for invoking this
        API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4
        authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ParticipantConnectValidationException |
                ParticipantConnectServiceQuotaExceededException | ParticipantConnectAccessDeniedException |
                ParticipantConnectThrottlingException | ParticipantConnectInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_attachment_upload(
                x_amz_bearer, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncParticipantWithRawResponse:
        return self._with_raw_response


class ParticipantWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_participant_authentication(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CancelParticipantAuthenticationErrorBody]:
        """Cancels the authentication session. The opted out branch of the Authenticate Customer flow block will be
        taken. The current supported channel is chat. This API is not supported for Apple Messages for Business,
        WhatsApp, or SMS chats. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon
        Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api(
                "/participant/cancel-authentication"
            ),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_participant_authentication_error_mapper,
            request_options=request_options,
        )

    def complete_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompleteAttachmentUploadErrorBody]:
        """Allows you to confirm that the attachment has been uploaded using the pre-signed URL provided in
        StartAttachmentUpload API. A conflict exception is thrown when an attachment with that identifier is already
        being uploaded. For security recommendations, see Connect Customer Chat security best practices. ConnectionToken
        is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not
        use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api(
                "/participant/complete-attachment-upload"
            ),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=complete_attachment_upload_error_mapper,
            request_options=request_options,
        )

    def create_participant_connection(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantConnectionRequest | ParticipantConnectionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateParticipantConnectionResponse, CreateParticipantConnectionErrorBody]:
        """Creates the participant's connection. For security recommendations, see Connect Customer Chat security best
        practices. For WebRTC security recommendations, see Connect Customer WebRTC security best practices.
        ParticipantToken is used for invoking this API instead of ConnectionToken. The participant token is valid for
        the lifetime of the participant – until they are part of a contact. For WebRTC participants, if they leave or
        are disconnected for 60 seconds, a new participant needs to be created using the CreateParticipant API. For
        WEBSOCKET Type: The response URL for has a connect expiry timeout of 100s. Clients must manually connect to the
        returned websocket URL and subscribe to the desired topic. For chat, you need to publish the following on the
        established websocket connection: {"topic":"aws/subscribe","content":{"topics":["aws/chat"]}} Upon websocket URL
        expiry, as specified in the response ConnectionExpiry parameter, clients need to call this API again to obtain a
        new websocket URL and perform the same steps as before. The expiry time for the connection token is different
        than the ChatDurationInMinutes. Expiry time for the connection token is 1 day. For WEBRTC_CONNECTION Type

        Args:
            x_amz_bearer: This is a header parameter. The ParticipantToken as obtained from StartChatContact API
                response.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/connection"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantConnectionRequest | ParticipantConnectionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateParticipantConnectionResponse],
            error_mapper=create_participant_connection_error_mapper,
            request_options=request_options,
        )

    def describe_view(
        self, view_token: str, x_amz_bearer: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeViewResponse, DescribeViewErrorBody]:
        """Retrieves the view for the specified view token. For security recommendations, see Connect Customer Chat
        security best practices.

        Args:
            view_token: An encrypted token originating from the interactive message of a ShowView block operation.
                Represents the desired view.
            x_amz_bearer: The connection token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/views/{ViewToken}"),
            path_params=[param[str]("ViewToken", view_token)],
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeViewResponse],
            error_mapper=describe_view_error_mapper,
            request_options=request_options,
        )

    def disconnect_participant(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisconnectParticipantErrorBody]:
        """Disconnects a participant. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/disconnect"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disconnect_participant_error_mapper,
            request_options=request_options,
        )

    def get_attachment(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAttachmentResponse, GetAttachmentErrorBody]:
        """Provides a pre-signed URL for download of a completed attachment. This is an asynchronous API for use with
        active contacts. For security recommendations, see Connect Customer Chat security best practices. The
        participant role CUSTOM_BOT is not permitted to access attachments customers may upload. An
        AccessDeniedException can indicate that the participant may be a CUSTOM_BOT, and it doesn't have access to
        attachments. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect
        Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/attachment"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAttachmentResponse],
            error_mapper=get_attachment_error_mapper,
            request_options=request_options,
        )

    def get_authentication_url(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAuthenticationUrlResponse, GetAuthenticationUrlErrorBody]:
        """Retrieves the AuthenticationUrl for the current authentication session for the AuthenticateCustomer flow
        block. For security recommendations, see Connect Customer Chat security best practices. This API can only be
        called within one minute of receiving the authenticationInitiated event. The current supported channel is chat.
        This API is not supported for Apple Messages for Business, WhatsApp, or SMS chats. ConnectionToken is used for
        invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature
        Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/authentication-url"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAuthenticationUrlResponse],
            error_mapper=get_authentication_url_error_mapper,
            request_options=request_options,
        )

    def get_transcript(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTranscriptResponse, GetTranscriptErrorBody]:
        """Retrieves a transcript of the session, including details about any attachments. For information about
        accessing past chat contact transcripts for a persistent chat, see Enable persistent chat. For security
        recommendations, see Connect Customer Chat security best practices. If you have a process that consumes events
        in the transcript of an chat that has ended, note that chat transcripts contain the following event content
        types if the event has occurred during the chat session:
        application/vnd.amazonaws.connect.event.participant.invited
        application/vnd.amazonaws.connect.event.participant.joined
        application/vnd.amazonaws.connect.event.participant.left application/vnd.amazonaws.connect.event.chat.ended
        application/vnd.amazonaws.connect.event.transfer.succeeded
        application/vnd.amazonaws.connect.event.transfer.failed ConnectionToken is used for invoking this API instead of
        ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/transcript"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTranscriptResponse],
            error_mapper=get_transcript_error_mapper,
            request_options=request_options,
        )

    def send_event(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantEventRequest | ParticipantEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendEventResponse, SendEventErrorBody]:
        """The application/vnd.amazonaws.connect.event.connection.acknowledged ContentType is no longer maintained since
        December 31, 2024. This event has been migrated to the CreateParticipantConnection API using the
        ConnectParticipant field. Sends an event. Message receipts are not supported when there are more than two active
        participants in the chat. Using the SendEvent API for message receipts when a supervisor is barged-in will
        result in a conflict exception. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/event"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantEventRequest | ParticipantEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendEventResponse],
            error_mapper=send_event_error_mapper,
            request_options=request_options,
        )

    def send_message(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantMessageRequest | ParticipantMessageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendMessageResponse, SendMessageErrorBody]:
        """Sends a message. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/message"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantMessageRequest | ParticipantMessageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendMessageResponse],
            error_mapper=send_message_error_mapper,
            request_options=request_options,
        )

    def start_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAttachmentUploadResponse, StartAttachmentUploadErrorBody]:
        """Provides a pre-signed Amazon S3 URL in response for uploading the file directly to S3. For security
        recommendations, see Connect Customer Chat security best practices. ConnectionToken is used for invoking this
        API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4
        authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api(
                "/participant/start-attachment-upload"
            ),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAttachmentUploadResponse],
            error_mapper=start_attachment_upload_error_mapper,
            request_options=request_options,
        )


class AsyncParticipantWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_participant_authentication(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CancelParticipantAuthenticationErrorBody]:
        """Cancels the authentication session. The opted out branch of the Authenticate Customer flow block will be
        taken. The current supported channel is chat. This API is not supported for Apple Messages for Business,
        WhatsApp, or SMS chats. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon
        Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api(
                "/participant/cancel-authentication"
            ),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantCancelAuthenticationRequest | ParticipantCancelAuthenticationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_participant_authentication_error_mapper,
            request_options=request_options,
        )

    async def complete_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompleteAttachmentUploadErrorBody]:
        """Allows you to confirm that the attachment has been uploaded using the pre-signed URL provided in
        StartAttachmentUpload API. A conflict exception is thrown when an attachment with that identifier is already
        being uploaded. For security recommendations, see Connect Customer Chat security best practices. ConnectionToken
        is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not
        use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api(
                "/participant/complete-attachment-upload"
            ),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ParticipantCompleteAttachmentUploadRequest | ParticipantCompleteAttachmentUploadRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=complete_attachment_upload_error_mapper,
            request_options=request_options,
        )

    async def create_participant_connection(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantConnectionRequest | ParticipantConnectionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateParticipantConnectionResponse, CreateParticipantConnectionErrorBody]:
        """Creates the participant's connection. For security recommendations, see Connect Customer Chat security best
        practices. For WebRTC security recommendations, see Connect Customer WebRTC security best practices.
        ParticipantToken is used for invoking this API instead of ConnectionToken. The participant token is valid for
        the lifetime of the participant – until they are part of a contact. For WebRTC participants, if they leave or
        are disconnected for 60 seconds, a new participant needs to be created using the CreateParticipant API. For
        WEBSOCKET Type: The response URL for has a connect expiry timeout of 100s. Clients must manually connect to the
        returned websocket URL and subscribe to the desired topic. For chat, you need to publish the following on the
        established websocket connection: {"topic":"aws/subscribe","content":{"topics":["aws/chat"]}} Upon websocket URL
        expiry, as specified in the response ConnectionExpiry parameter, clients need to call this API again to obtain a
        new websocket URL and perform the same steps as before. The expiry time for the connection token is different
        than the ChatDurationInMinutes. Expiry time for the connection token is 1 day. For WEBRTC_CONNECTION Type

        Args:
            x_amz_bearer: This is a header parameter. The ParticipantToken as obtained from StartChatContact API
                response.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/connection"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantConnectionRequest | ParticipantConnectionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateParticipantConnectionResponse],
            error_mapper=create_participant_connection_error_mapper,
            request_options=request_options,
        )

    async def describe_view(
        self, view_token: str, x_amz_bearer: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeViewResponse, DescribeViewErrorBody]:
        """Retrieves the view for the specified view token. For security recommendations, see Connect Customer Chat
        security best practices.

        Args:
            view_token: An encrypted token originating from the interactive message of a ShowView block operation.
                Represents the desired view.
            x_amz_bearer: The connection token.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/views/{ViewToken}"),
            path_params=[param[str]("ViewToken", view_token)],
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeViewResponse],
            error_mapper=describe_view_error_mapper,
            request_options=request_options,
        )

    async def disconnect_participant(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisconnectParticipantErrorBody]:
        """Disconnects a participant. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/disconnect"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantDisconnectRequest | ParticipantDisconnectRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disconnect_participant_error_mapper,
            request_options=request_options,
        )

    async def get_attachment(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAttachmentResponse, GetAttachmentErrorBody]:
        """Provides a pre-signed URL for download of a completed attachment. This is an asynchronous API for use with
        active contacts. For security recommendations, see Connect Customer Chat security best practices. The
        participant role CUSTOM_BOT is not permitted to access attachments customers may upload. An
        AccessDeniedException can indicate that the participant may be a CUSTOM_BOT, and it doesn't have access to
        attachments. ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect
        Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/attachment"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantAttachmentRequest | ParticipantAttachmentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAttachmentResponse],
            error_mapper=get_attachment_error_mapper,
            request_options=request_options,
        )

    async def get_authentication_url(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAuthenticationUrlResponse, GetAuthenticationUrlErrorBody]:
        """Retrieves the AuthenticationUrl for the current authentication session for the AuthenticateCustomer flow
        block. For security recommendations, see Connect Customer Chat security best practices. This API can only be
        called within one minute of receiving the authenticationInitiated event. The current supported channel is chat.
        This API is not supported for Apple Messages for Business, WhatsApp, or SMS chats. ConnectionToken is used for
        invoking this API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature
        Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/authentication-url"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantAuthenticationUrlRequest | ParticipantAuthenticationUrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAuthenticationUrlResponse],
            error_mapper=get_authentication_url_error_mapper,
            request_options=request_options,
        )

    async def get_transcript(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTranscriptResponse, GetTranscriptErrorBody]:
        """Retrieves a transcript of the session, including details about any attachments. For information about
        accessing past chat contact transcripts for a persistent chat, see Enable persistent chat. For security
        recommendations, see Connect Customer Chat security best practices. If you have a process that consumes events
        in the transcript of an chat that has ended, note that chat transcripts contain the following event content
        types if the event has occurred during the chat session:
        application/vnd.amazonaws.connect.event.participant.invited
        application/vnd.amazonaws.connect.event.participant.joined
        application/vnd.amazonaws.connect.event.participant.left application/vnd.amazonaws.connect.event.chat.ended
        application/vnd.amazonaws.connect.event.transfer.succeeded
        application/vnd.amazonaws.connect.event.transfer.failed ConnectionToken is used for invoking this API instead of
        ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/transcript"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantTranscriptRequest | ParticipantTranscriptRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTranscriptResponse],
            error_mapper=get_transcript_error_mapper,
            request_options=request_options,
        )

    async def send_event(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantEventRequest | ParticipantEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendEventResponse, SendEventErrorBody]:
        """The application/vnd.amazonaws.connect.event.connection.acknowledged ContentType is no longer maintained since
        December 31, 2024. This event has been migrated to the CreateParticipantConnection API using the
        ConnectParticipant field. Sends an event. Message receipts are not supported when there are more than two active
        participants in the chat. Using the SendEvent API for message receipts when a supervisor is barged-in will
        result in a conflict exception. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/event"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantEventRequest | ParticipantEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendEventResponse],
            error_mapper=send_event_error_mapper,
            request_options=request_options,
        )

    async def send_message(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantMessageRequest | ParticipantMessageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendMessageResponse, SendMessageErrorBody]:
        """Sends a message. For security recommendations, see Connect Customer Chat security best practices.
        ConnectionToken is used for invoking this API instead of ParticipantToken. The Amazon Connect Participant
        Service APIs do not use Signature Version 4 authentication.

        Args:
            x_amz_bearer: The authentication token associated with the connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api("/participant/message"),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ParticipantMessageRequest | ParticipantMessageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendMessageResponse],
            error_mapper=send_message_error_mapper,
            request_options=request_options,
        )

    async def start_attachment_upload(
        self,
        x_amz_bearer: str,
        *,
        body: ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAttachmentUploadResponse, StartAttachmentUploadErrorBody]:
        """Provides a pre-signed Amazon S3 URL in response for uploading the file directly to S3. For security
        recommendations, see Connect Customer Chat security best practices. ConnectionToken is used for invoking this
        API instead of ParticipantToken. The Amazon Connect Participant Service APIs do not use Signature Version 4
        authentication.

        Args:
            x_amz_bearer: The authentication token associated with the participant's connection.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_participant_api(
                "/participant/start-attachment-upload"
            ),
            headers=[param[str]("X-Amz-Bearer", x_amz_bearer), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ParticipantStartAttachmentUploadRequest | ParticipantStartAttachmentUploadRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAttachmentUploadResponse],
            error_mapper=start_attachment_upload_error_mapper,
            request_options=request_options,
        )
