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
from ..errors.batch_put_contact_error import BatchPutContactErrorBody, batch_put_contact_error_mapper
from ..errors.create_contact_error import CreateContactErrorBody, create_contact_error_mapper
from ..errors.create_participant_error import CreateParticipantErrorBody, create_participant_error_mapper
from ..errors.create_persistent_contact_association_error import (
    CreatePersistentContactAssociationErrorBody,
    create_persistent_contact_association_error_mapper,
)
from ..errors.delete_contact_data_error import DeleteContactDataErrorBody, delete_contact_data_error_mapper
from ..errors.describe_contact_error import DescribeContactErrorBody, describe_contact_error_mapper
from ..errors.dismiss_user_contact_error import DismissUserContactErrorBody, dismiss_user_contact_error_mapper
from ..errors.get_contact_attributes_error import GetContactAttributesErrorBody, get_contact_attributes_error_mapper
from ..errors.list_associated_contacts_error import (
    ListAssociatedContactsErrorBody,
    list_associated_contacts_error_mapper,
)
from ..errors.list_contact_references_error import ListContactReferencesErrorBody, list_contact_references_error_mapper
from ..errors.list_realtime_contact_analysis_segments_v2_error import (
    ListRealtimeContactAnalysisSegmentsV2ErrorBody,
    list_realtime_contact_analysis_segments_v2_error_mapper,
)
from ..errors.monitor_contact_error import MonitorContactErrorBody, monitor_contact_error_mapper
from ..errors.pause_contact_error import PauseContactErrorBody, pause_contact_error_mapper
from ..errors.resume_contact_error import ResumeContactErrorBody, resume_contact_error_mapper
from ..errors.resume_contact_recording_error import (
    ResumeContactRecordingErrorBody,
    resume_contact_recording_error_mapper,
)
from ..errors.search_contacts_error import SearchContactsErrorBody, search_contacts_error_mapper
from ..errors.start_assistant_contact_error import StartAssistantContactErrorBody, start_assistant_contact_error_mapper
from ..errors.start_chat_contact_error import StartChatContactErrorBody, start_chat_contact_error_mapper
from ..errors.start_contact_conversational_analytics_job_error import (
    StartContactConversationalAnalyticsJobErrorBody,
    start_contact_conversational_analytics_job_error_mapper,
)
from ..errors.start_contact_media_processing_error import (
    StartContactMediaProcessingErrorBody,
    start_contact_media_processing_error_mapper,
)
from ..errors.start_contact_recording_error import StartContactRecordingErrorBody, start_contact_recording_error_mapper
from ..errors.start_contact_streaming_error import StartContactStreamingErrorBody, start_contact_streaming_error_mapper
from ..errors.start_email_contact_error import StartEmailContactErrorBody, start_email_contact_error_mapper
from ..errors.start_outbound_chat_contact_error import (
    StartOutboundChatContactErrorBody,
    start_outbound_chat_contact_error_mapper,
)
from ..errors.start_outbound_email_contact_error import (
    StartOutboundEmailContactErrorBody,
    start_outbound_email_contact_error_mapper,
)
from ..errors.start_outbound_voice_contact_error import (
    StartOutboundVoiceContactErrorBody,
    start_outbound_voice_contact_error_mapper,
)
from ..errors.start_screen_sharing_error import StartScreenSharingErrorBody, start_screen_sharing_error_mapper
from ..errors.start_task_contact_error import StartTaskContactErrorBody, start_task_contact_error_mapper
from ..errors.start_web_rtc_contact_error import StartWebRtcContactErrorBody, start_web_rtc_contact_error_mapper
from ..errors.stop_contact_error import StopContactErrorBody, stop_contact_error_mapper
from ..errors.stop_contact_media_processing_error import (
    StopContactMediaProcessingErrorBody,
    stop_contact_media_processing_error_mapper,
)
from ..errors.stop_contact_recording_error import StopContactRecordingErrorBody, stop_contact_recording_error_mapper
from ..errors.stop_contact_streaming_error import StopContactStreamingErrorBody, stop_contact_streaming_error_mapper
from ..errors.suspend_contact_recording_error import (
    SuspendContactRecordingErrorBody,
    suspend_contact_recording_error_mapper,
)
from ..errors.tag_contact_error import TagContactErrorBody, tag_contact_error_mapper
from ..errors.transfer_contact_error import TransferContactErrorBody, transfer_contact_error_mapper
from ..errors.untag_contact_error import UntagContactErrorBody, untag_contact_error_mapper
from ..errors.update_contact_attributes_error import (
    UpdateContactAttributesErrorBody,
    update_contact_attributes_error_mapper,
)
from ..errors.update_contact_error import UpdateContactErrorBody, update_contact_error_mapper
from ..errors.update_contact_schedule_error import UpdateContactScheduleErrorBody, update_contact_schedule_error_mapper
from ..errors.update_contact_task_template_error import (
    UpdateContactTaskTemplateErrorBody,
    update_contact_task_template_error_mapper,
)
from ..errors.update_participant_authentication_error import (
    UpdateParticipantAuthenticationErrorBody,
    update_participant_authentication_error_mapper,
)
from ..errors.update_participant_role_config_error import (
    UpdateParticipantRoleConfigErrorBody,
    update_participant_role_config_error_mapper,
)
from ..models.batch_put_contact_response import BatchPutContactResponse
from ..models.contact_assistant_request import ContactAssistantRequest, ContactAssistantRequestDict
from ..models.contact_attributes_request import ContactAttributesRequest, ContactAttributesRequestDict
from ..models.contact_batch_request import ContactBatchRequest, ContactBatchRequestDict
from ..models.contact_chat_request import ContactChatRequest, ContactChatRequestDict
from ..models.contact_create_contact_request import ContactCreateContactRequest, ContactCreateContactRequestDict
from ..models.contact_create_participant_request import (
    ContactCreateParticipantRequest,
    ContactCreateParticipantRequestDict,
)
from ..models.contact_delete_request import ContactDeleteRequest, ContactDeleteRequestDict
from ..models.contact_email_request import ContactEmailRequest, ContactEmailRequestDict
from ..models.contact_list_real_time_analysis_segments_v2_request import (
    ContactListRealTimeAnalysisSegmentsV2Request,
    ContactListRealTimeAnalysisSegmentsV2RequestDict,
)
from ..models.contact_monitor_request import ContactMonitorRequest, ContactMonitorRequestDict
from ..models.contact_outbound_chat_request import ContactOutboundChatRequest, ContactOutboundChatRequestDict
from ..models.contact_outbound_email_request import ContactOutboundEmailRequest, ContactOutboundEmailRequestDict
from ..models.contact_outbound_voice_request import ContactOutboundVoiceRequest, ContactOutboundVoiceRequestDict
from ..models.contact_participant_role_config_request import (
    ContactParticipantRoleConfigRequest,
    ContactParticipantRoleConfigRequestDict,
)
from ..models.contact_pause_request import ContactPauseRequest, ContactPauseRequestDict
from ..models.contact_persistent_contact_association_request import (
    ContactPersistentContactAssociationRequest,
    ContactPersistentContactAssociationRequestDict,
)
from ..models.contact_resume_recording_request import ContactResumeRecordingRequest, ContactResumeRecordingRequestDict
from ..models.contact_resume_request import ContactResumeRequest, ContactResumeRequestDict
from ..models.contact_schedule_request import ContactScheduleRequest, ContactScheduleRequestDict
from ..models.contact_screen_sharing_request import ContactScreenSharingRequest, ContactScreenSharingRequestDict
from ..models.contact_start_contact_media_processing_request import (
    ContactStartContactMediaProcessingRequest,
    ContactStartContactMediaProcessingRequestDict,
)
from ..models.contact_start_conversational_analytics_job_request import (
    ContactStartConversationalAnalyticsJobRequest,
    ContactStartConversationalAnalyticsJobRequestDict,
)
from ..models.contact_start_recording_request import ContactStartRecordingRequest, ContactStartRecordingRequestDict
from ..models.contact_start_streaming_request import ContactStartStreamingRequest, ContactStartStreamingRequestDict
from ..models.contact_stop_contact_media_processing_request import (
    ContactStopContactMediaProcessingRequest,
    ContactStopContactMediaProcessingRequestDict,
)
from ..models.contact_stop_recording_request import ContactStopRecordingRequest, ContactStopRecordingRequestDict
from ..models.contact_stop_request import ContactStopRequest, ContactStopRequestDict
from ..models.contact_stop_streaming_request import ContactStopStreamingRequest, ContactStopStreamingRequestDict
from ..models.contact_suspend_recording_request import (
    ContactSuspendRecordingRequest,
    ContactSuspendRecordingRequestDict,
)
from ..models.contact_tags_request import ContactTagsRequest, ContactTagsRequestDict
from ..models.contact_task_request import ContactTaskRequest, ContactTaskRequestDict
from ..models.contact_task_template_request import ContactTaskTemplateRequest, ContactTaskTemplateRequestDict
from ..models.contact_transfer_request import ContactTransferRequest, ContactTransferRequestDict
from ..models.contact_update_participant_authentication_request import (
    ContactUpdateParticipantAuthenticationRequest,
    ContactUpdateParticipantAuthenticationRequestDict,
)
from ..models.contact_webrtc_request import ContactWebrtcRequest, ContactWebrtcRequestDict
from ..models.contacts_request import ContactsRequest, ContactsRequestDict
from ..models.create_contact_response import CreateContactResponse
from ..models.create_participant_response import CreateParticipantResponse
from ..models.create_persistent_contact_association_response import CreatePersistentContactAssociationResponse
from ..models.describe_contact_response import DescribeContactResponse
from ..models.enums.reference_type import ReferenceTypeOrStr
from ..models.get_contact_attributes_response import GetContactAttributesResponse
from ..models.list_associated_contacts_response import ListAssociatedContactsResponse
from ..models.list_contact_references_response import ListContactReferencesResponse
from ..models.list_realtime_contact_analysis_segments_v2_response import ListRealtimeContactAnalysisSegmentsV2Response
from ..models.monitor_contact_response import MonitorContactResponse
from ..models.search_contacts_request import SearchContactsRequest, SearchContactsRequestDict
from ..models.search_contacts_response import SearchContactsResponse
from ..models.start_assistant_contact_response import StartAssistantContactResponse
from ..models.start_chat_contact_response import StartChatContactResponse
from ..models.start_contact_conversational_analytics_job_response import StartContactConversationalAnalyticsJobResponse
from ..models.start_contact_streaming_response import StartContactStreamingResponse
from ..models.start_email_contact_response import StartEmailContactResponse
from ..models.start_outbound_chat_contact_response import StartOutboundChatContactResponse
from ..models.start_outbound_email_contact_response import StartOutboundEmailContactResponse
from ..models.start_outbound_voice_contact_response import StartOutboundVoiceContactResponse
from ..models.start_task_contact_response import StartTaskContactResponse
from ..models.start_web_rtc_contact_response import StartWebRtcContactResponse
from ..models.transfer_contact_response import TransferContactResponse
from ..models.users_contact_request import UsersContactRequest, UsersContactRequestDict
from ..server.server import Server


class Contacts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactsWithRawResponse(client, server, auth)

    def batch_put_contact(
        self,
        instance_id: str,
        *,
        body: ContactBatchRequest | ContactBatchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchPutContactResponse:
        """Only the Connect Customer outbound campaigns service principal is allowed to assume a role in your account
        and call this API. Allows you to create a batch of contacts in Connect Customer. The outbound campaigns
        capability ingests dial requests via the PutDialRequestBatch API. It then uses BatchPutContact to create
        contacts corresponding to those dial requests. If agents are available, the dial requests are dialed out, which
        results in a voice call. The resulting voice call uses the same contactId that was created by BatchPutContact.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_put_contact(instance_id, body=body, request_options=request_options)
        )

    def create_contact(
        self,
        *,
        body: ContactCreateContactRequest | ContactCreateContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContactResponse:
        """Only the VOICE, EMAIL, and TASK channels are supported. For VOICE: The supported initiation method is
        TRANSFER. The contacts created with this initiation method have a subtype connect:ExternalAudio. For EMAIL: The
        supported initiation methods are OUTBOUND, AGENT_REPLY, and FLOW. For TASK: The supported initiation method is
        API. Contacts created with this API have a sub-type of connect:ExternalTask. Creates a new VOICE, EMAIL, or TASK
        contact. After a contact is created, you can move it to the desired state by using the InitiateAs parameter.
        While you can use API to create task contacts that are in the COMPLETED state, you must contact Amazon Web
        Services Support before using it for bulk import use cases. Bulk import causes your requests to be throttled or
        fail if your CreateContact limits aren't high enough.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; IdempotencyException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_contact(body=body, request_options=request_options))

    def create_participant(
        self,
        *,
        body: ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateParticipantResponse:
        """Adds a new participant into an on-going chat contact or webRTC call. For more information, see Customize chat
        flow experiences by integrating custom participants or Enable multi-user web, in-app, and video calling.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceException InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidRequestException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_participant(body=body, request_options=request_options))

    def create_persistent_contact_association(
        self,
        instance_id: str,
        initial_contact_id: str,
        *,
        body: ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePersistentContactAssociationResponse:
        """Enables rehydration of chats for the lifespan of a contact. For more information about chat rehydration, see
        Enable persistent chat in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            initial_contact_id: This is the contactId of the current contact that the CreatePersistentContactAssociation
                API is being called from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_persistent_contact_association(
                instance_id, initial_contact_id, body=body, request_options=request_options
            ),
        )

    def delete_contact_data(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactDeleteRequest | ContactDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified fields containing personally identifiable information (PII) from a contact in the
        specified Connect Customer instance. We redact PII (such as customer endpoints, additional email recipients, and
        the email subject) from the contact and its associated contact trace record (CTR). The contact must be in a
        terminated state. This deletion is permanent and cannot be undone. Performing this operation permanently deletes
        the specified PII. There is no retention period; you cannot recover the data after deletion. We remove only the
        fields that Connect Customer identifies and stores as PII. Any PII that you place in fields outside the scope of
        this operation remains your responsibility to remove.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. You can delete PII only from a contact that has been disconnected
                (is in a terminated state).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContactNotTerminatedException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | ContactNotTerminatedException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_data(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    def describe_contact(
        self, instance_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeContactResponse:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        contact. Use cases Following are common uses cases for this API: Retrieve contact information such as the
        caller's phone number and the specific number the caller dialed to integrate into custom monitoring or custom
        agent experience solutions. Detect when a customer chat session disconnects due to a network issue on the
        agent's end. Use the DisconnectReason field in the ContactTraceRecord to detect this event and then re-queue the
        chat for followup. Identify after contact work (ACW) duration and call recordings information when a COMPLETED
        event is received by using the contact event stream. Important things to know SystemEndpoint is not populated
        for contacts with initiation method of MONITOR, QUEUE_TRANSFER, or CALLBACK Contact information remains
        available in Connect Customer for 24 months from the InitiationTimestamp, and then it is deleted. Only contact
        information that is available in Connect Customer is returned by this API. Endpoints: See Connect Customer
        endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_contact(instance_id, contact_id, request_options=request_options)
        )

    def dismiss_user_contact(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersContactRequest | UsersContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Dismisses contacts from an agent’s CCP and returns the agent to an available state, which allows the agent to
        receive a new routed contact. Contacts can only be dismissed if they are in a MISSED, ERROR, ENDED, or REJECTED
        state in the Agent Event Stream.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.dismiss_user_contact(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    def get_contact_attributes(
        self, instance_id: str, initial_contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetContactAttributesResponse:
        """Retrieves the contact attributes for the specified contact.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            initial_contact_id: The identifier of the initial contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_attributes(
                instance_id, initial_contact_id, request_options=request_options
            ),
        )

    def list_associated_contacts(
        self,
        instance_id: str,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAssociatedContactsResponse:
        """Provides information about contact tree, a list of associated contacts with a unique identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_associated_contacts(
                instance_id, contact_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_contact_references(
        self,
        instance_id: str,
        contact_id: str,
        reference_types: list[ReferenceTypeOrStr],
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContactReferencesResponse:
        """This API is in preview release for Connect Customer and is subject to change. For the specified
        referenceTypes, returns a list of references associated with the contact. References are links to documents that
        are related to a contact, such as emails, attachments, or URLs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the initial contact.
            reference_types: The type of reference.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set, because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_contact_references(
                instance_id, contact_id, reference_types, next_token=next_token, request_options=request_options
            ),
        )

    def list_realtime_contact_analysis_segments_v2(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRealtimeContactAnalysisSegmentsV2Response:
        """Provides a list of analysis segments for a real-time chat analysis session. This API supports CHAT channels
        only. This API does not support VOICE. If you attempt to use it for VOICE, an InvalidRequestException occurs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException
                OutputTypeNotFoundException; ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidRequestException | AccessDeniedException | OutputTypeNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_realtime_contact_analysis_segments_v2(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    def monitor_contact(
        self,
        *,
        body: ContactMonitorRequest | ContactMonitorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MonitorContactResponse:
        """Initiates silent monitoring of a contact. The Contact Control Panel (CCP) of the user specified by userId
        will be set to silent monitoring mode on the contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.monitor_contact(body=body, request_options=request_options))

    def pause_contact(
        self,
        *,
        body: ContactPauseRequest | ContactPauseRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Pauses an ongoing task or email contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.pause_contact(body=body, request_options=request_options))

    def resume_contact(
        self,
        *,
        body: ContactResumeRequest | ContactResumeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Resumes a task or email contact in a paused state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.resume_contact(body=body, request_options=request_options))

    def resume_contact_recording(
        self,
        *,
        body: ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """When a contact is being recorded, and the recording has been suspended using SuspendContactRecording, this
        API resumes recording whatever recording is selected in the flow configuration: call, screen, or both. If only
        call recording or only screen recording is enabled, then it would resume. Voice and screen recordings are
        supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidActiveRegionException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.resume_contact_recording(body=body, request_options=request_options))

    def search_contacts(
        self,
        *,
        body: SearchContactsRequest | SearchContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchContactsResponse:
        """Searches contacts in an Connect Customer instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.search_contacts(body=body, request_options=request_options))

    def start_assistant_contact(
        self,
        *,
        body: ContactAssistantRequest | ContactAssistantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAssistantContactResponse:
        """Starts a chat contact with an AI agent. Use the returned ParticipantToken with the
        CreateParticipantConnection operation. For more information about chat, see the following topics in the Connect
        Customer Administrator Guide: Concepts: Web and mobile messaging capabilities in Connect Customer Connect
        Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | LimitExceededException
                | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_assistant_contact(body=body, request_options=request_options))

    def start_chat_contact(
        self,
        *,
        body: ContactChatRequest | ContactChatRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartChatContactResponse:
        """Initiates a flow to start a new chat for the customer. Response of this API provides a token required to
        obtain credentials from the CreateParticipantConnection API in the Connect Customer Participant Service. When a
        new chat contact is successfully created, clients must subscribe to the participant’s connection for the created
        chat within 5 minutes. This is achieved by invoking CreateParticipantConnection with WEBSOCKET and
        CONNECTION_CREDENTIALS. To receive connection information directly in the response, set ConnectionTypes on the
        request. To initiate real-time message streaming when the chat is created, set ChatStreamingConfiguration on the
        request. Both parameters are optional. A 429 error occurs in the following situations: API rate limit is
        exceeded. API TPS throttling returns a TooManyRequests exception. The quota for concurrent active chats is
        exceeded. Active chat throttling returns a LimitExceededException. If you use the ChatDurationInMinutes
        parameter and receive a 400 error, your account may not support the ability to configure custom chat durations.
        For more information, contact Amazon Web Services Support. For more information about chat, see the following
        topics in

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException LimitExceededException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_chat_contact(body=body, request_options=request_options))

    def start_contact_conversational_analytics_job(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartContactConversationalAnalyticsJobResponse:
        """Starts a Contact Lens post-call analytics job for the specified contact. This API runs Conversational
        Analytics post-contact analysis on a voice recording that is already attached to the contact, generating
        transcription, sentiment analysis, redaction, and summarization results based on the provided configuration. A
        voice recording must already be attached to the contact before calling this API. Use CreateAttachedFile to
        attach a recording from an S3 source URI. For example, you can call CreateContact, then CreateAttachedFile, then
        StartContactConversationalAnalyticsJob to create a contact, attach a recording, and run post-call analytics.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.start_contact_conversational_analytics_job(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    def start_contact_media_processing(
        self,
        *,
        body: ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables in-flight message processing for an ongoing chat session. Message processing will stay active for the
        rest of the chat, even if an individual contact segment ends.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.start_contact_media_processing(body=body, request_options=request_options)
        )

    def start_contact_recording(
        self,
        *,
        body: ContactStartRecordingRequest | ContactStartRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts recording the contact: If the API is called before the agent joins the call, recording starts when the
        agent joins the call. If the API is called after the agent joins the call, recording starts at the time of the
        API call. StartContactRecording is a one-time action. For example, if you use StopContactRecording to stop
        recording an ongoing call, you can't use StartContactRecording to restart it. For scenarios where the recording
        has started and you want to suspend and resume it, such as when collecting sensitive information (for example, a
        credit card number), use SuspendContactRecording and ResumeContactRecording. You can use this API to override
        the recording behavior configured in the Set recording behavior block. Only voice recordings are supported at
        this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ``error`` is ``InvalidActiveRegionException |
                ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_contact_recording(body=body, request_options=request_options))

    def start_contact_streaming(
        self,
        *,
        body: ContactStartStreamingRequest | ContactStartStreamingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartContactStreamingResponse:
        """Initiates real-time message streaming for a new chat contact. For more information about message streaming,
        see Enable real-time chat message streaming in the Connect Customer Administrator Guide. For more information
        about chat, see the following topics in the Connect Customer Administrator Guide: Concepts: Web and mobile
        messaging capabilities in Connect Customer Connect Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException LimitExceededException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_contact_streaming(body=body, request_options=request_options))

    def start_email_contact(
        self,
        *,
        body: ContactEmailRequest | ContactEmailRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartEmailContactResponse:
        """Creates an inbound email contact and initiates a flow to start the email contact for the customer. Response
        of this API provides the ContactId of the email contact created.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.start_email_contact(body=body, request_options=request_options))

    def start_outbound_chat_contact(
        self,
        *,
        body: ContactOutboundChatRequest | ContactOutboundChatRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartOutboundChatContactResponse:
        """Initiates a new outbound SMS or WhatsApp contact to a customer. Response of this API provides the ContactId
        of the outbound SMS or WhatsApp contact created. SourceEndpoint only supports Endpoints with
        CONNECT_PHONENUMBER_ARN as Type and DestinationEndpoint only supports Endpoints with TELEPHONE_NUMBER as Type.
        ContactFlowId initiates the flow to manage the new contact created. This API can be used to initiate outbound
        SMS or WhatsApp contacts for an agent, or it can also deflect an ongoing contact to an outbound SMS or WhatsApp
        contact by using the StartOutboundChatContact Flow Action. For more information about using SMS or WhatsApp in
        Connect Customer, see the following topics in the Connect Customer Administrator Guide: Set up SMS messaging
        Request an SMS-enabled phone number through Amazon Web Services End User Messaging SMS Set up WhatsApp Business
        messaging

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_outbound_chat_contact(body=body, request_options=request_options))

    def start_outbound_email_contact(
        self,
        *,
        body: ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartOutboundEmailContactResponse:
        """Initiates a flow to send an agent reply or outbound email contact (created from the CreateContact API) to a
        customer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.start_outbound_email_contact(body=body, request_options=request_options))

    def start_outbound_voice_contact(
        self,
        *,
        body: ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartOutboundVoiceContactResponse:
        """Places an outbound call to a contact, and then initiates the flow. It performs the actions in the flow that's
        specified (in ContactFlowId). Agents do not initiate the outbound API, which means that they do not dial the
        contact. If the flow places an outbound call to a contact, and then puts the contact in queue, the call is then
        routed to the agent, like any other inbound case. Dialing timeout for this operation can be configured with the
        “RingTimeoutInSeconds” parameter. If not specified, the default dialing timeout will be 60 seconds which means
        if the call is not connected within 60 seconds, it fails. UK numbers with a 447 prefix are not allowed by
        default. Before you can dial these UK mobile numbers, you must submit a service quota increase request. For more
        information, see Connect Customer Service Quotas in the Connect Customer Administrator Guide. Campaign calls are
        not allowed by default. Before you can make a call with TrafficType = CAMPAIGN, you must submit a service quota
        increase request to the quota Connect Customer campaigns. For Preview dialing mode, only the Amazon Connect
        outbound campaigns service principal is allowed to assume a role in your account and call this

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DestinationNotAllowedException; OutboundContactNotPermittedException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException ResourceNotFoundException
                ``error`` is ``InvalidParameterException | DestinationNotAllowedException | ResourceNotFoundException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_outbound_voice_contact(body=body, request_options=request_options))

    def start_screen_sharing(
        self,
        *,
        body: ContactScreenSharingRequest | ContactScreenSharingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts screen sharing for a contact. For more information about screen sharing, see Set up in-app, web, video
        calling, and screen sharing capabilities in the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.start_screen_sharing(body=body, request_options=request_options))

    def start_task_contact(
        self,
        *,
        body: ContactTaskRequest | ContactTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartTaskContactResponse:
        """Initiates a flow to start a new task contact. For more information about task contacts, see Concepts: Tasks
        in Connect Customer in the Connect Customer Administrator Guide. When using PreviousContactId and
        RelatedContactId input parameters, note the following: PreviousContactId Any updates to user-defined task
        contact attributes on any contact linked through the same PreviousContactId will affect every contact in the
        chain. There can be a maximum of 12 linked task contacts in a chain. That is, 12 task contacts can be created
        that share the same PreviousContactId. RelatedContactId Copies contact attributes from the related task contact
        to the new contact. Any update on attributes in a new task contact does not update attributes on previous
        contact. There’s no limit on the number of task contacts that can be created that use the same RelatedContactId.
        In addition, when calling StartTaskContact include only one of these parameters: ContactFlowID, QuickConnectID,
        or TaskTemplateID. Only one parameter is required as long as the task template has a flow configured to run it.
        If more than one parameter is specified, or only the TaskTemplateID is specified but it does not have a flow
        confi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.start_task_contact(body=body, request_options=request_options))

    def start_web_rtc_contact(
        self,
        *,
        body: ContactWebrtcRequest | ContactWebrtcRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartWebRtcContactResponse:
        """Places an inbound in-app, web, or video call to a contact, and then initiates the flow. It performs the
        actions in the flow that are specified (in ContactFlowId) and present in the Connect Customer instance
        (specified as InstanceId).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | LimitExceededException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.start_web_rtc_contact(body=body, request_options=request_options))

    def stop_contact(
        self,
        *,
        body: ContactStopRequest | ContactStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Ends the specified contact. Use this API to stop queued callbacks. It does not work for voice contacts that
        use the following initiation methods: DISCONNECT TRANSFER QUEUE_TRANSFER EXTERNAL_OUTBOUND MONITOR Chat and task
        contacts can be terminated in any state, regardless of initiation method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContactNotFoundException InternalServiceException InvalidActiveRegionException;
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidActiveRegionException | ResourceNotFoundException | ContactNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.stop_contact(body=body, request_options=request_options))

    def stop_contact_media_processing(
        self,
        *,
        body: ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops in-flight message processing for an ongoing chat session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | LimitExceededException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.stop_contact_media_processing(body=body, request_options=request_options))

    def stop_contact_recording(
        self,
        *,
        body: ContactStopRecordingRequest | ContactStopRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops recording a call when a contact is being recorded. StopContactRecording is a one-time action. If you
        use StopContactRecording to stop recording an ongoing call, you can't use StartContactRecording to restart it.
        For scenarios where the recording has started and you want to suspend it for sensitive information (for example,
        to collect a credit card number), and then restart it, use SuspendContactRecording and ResumeContactRecording.
        Only voice recordings are supported at this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidActiveRegionException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.stop_contact_recording(body=body, request_options=request_options))

    def stop_contact_streaming(
        self,
        *,
        body: ContactStopStreamingRequest | ContactStopStreamingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Ends message streaming on a specified contact. To restart message streaming on that contact, call the
        StartContactStreaming API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.stop_contact_streaming(body=body, request_options=request_options))

    def suspend_contact_recording(
        self,
        *,
        body: ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """When a contact is being recorded, this API suspends recording whatever is selected in the flow configuration:
        call (IVR or agent), screen, or both. If only call recording or only screen recording is enabled, then it would
        be suspended. For example, you might suspend the screen recording while collecting sensitive information, such
        as a credit card number. Then use ResumeContactRecording to restart recording the screen. The period of time
        that the recording is suspended is filled with silence in the final recording. Voice (IVR, agent) and screen
        recordings are supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidActiveRegionException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.suspend_contact_recording(body=body, request_options=request_options))

    def tag_contact(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds the specified tags to the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidActiveRegionException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.tag_contact(body=body, request_options=request_options))

    def transfer_contact(
        self,
        *,
        body: ContactTransferRequest | ContactTransferRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TransferContactResponse:
        """Transfers TASK or EMAIL contacts from one agent or queue to another agent or queue at any point after a
        contact is created. You can transfer a contact to another queue by providing the flow which orchestrates the
        contact to the destination queue. This gives you more control over contact handling and helps you adhere to the
        service level agreement (SLA) guaranteed to your customers. Note the following requirements: Transfer is only
        supported for TASK and EMAIL contacts. Do not use both QueueId and UserId in the same call. The following flow
        types are supported: Inbound flow, Transfer to agent flow, and Transfer to queue flow. The TransferContact API
        can be called only on active contacts. A contact cannot be transferred more than 11 times.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.transfer_contact(body=body, request_options=request_options))

    def untag_contact(
        self,
        contact_id: str,
        instance_id: str,
        tag_keys: list[str],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified tags from the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            contact_id: The identifier of the contact in this instance of Connect Customer.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            tag_keys: A list of tag keys. Existing tags on the contact whose keys are members of this list will be
                removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidActiveRegionException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_contact(contact_id, instance_id, tag_keys, request_options=request_options)
        )

    def update_contact(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """This API is in preview release for Connect Customer and is subject to change. Adds or updates user-defined
        contact information associated with the specified contact. At least one field to be updated must be present in
        the request. You can add or update user-defined contact information for both ongoing and completed contacts.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. This is the identifier of the contact associated with the first
                interaction with your contact center.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidActiveRegionException;
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidActiveRegionException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact(instance_id, contact_id, body=body, request_options=request_options)
        )

    def update_contact_attributes(
        self,
        *,
        body: ContactAttributesRequest | ContactAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates user-defined contact attributes associated with the specified contact. You can create or
        update user-defined attributes for both ongoing and completed contacts. For example, while the call is active,
        you can update the customer's name or the reason the customer called. You can add notes about steps that the
        agent took during the call that display to the next agent that takes the call. You can also update attributes
        for a contact using data from your CRM application and save the data with the contact in Connect Customer. You
        could also flag calls for additional analysis, such as legal review or to identify abusive callers. Contact
        attributes are available in Connect Customer for 24 months, and are then deleted. For information about contact
        record retention and the maximum size of the contact record attributes section, see Feature specifications in
        the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ``error`` is ``InvalidActiveRegionException |
                ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.update_contact_attributes(body=body, request_options=request_options))

    def update_contact_schedule(
        self,
        *,
        body: ContactScheduleRequest | ContactScheduleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the scheduled time of a task contact that is already scheduled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.update_contact_schedule(body=body, request_options=request_options))

    def update_contact_task_template(
        self,
        *,
        body: ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the task template association on an existing task contact. You can update the task template on a
        contact before assignment to support tasks that are created without a template (for example Rules or disconnect
        flows) or change the agent interaction form to represent the latest task data (for example an initial request
        that was submitted as a refund gets updated to an account cancellation and requires a new template). This
        operation can only be used with task contacts that are in progress and not connected to an agent. A task
        template can be updated a maximum of 5 times per contact. The task's references must be compatible with the
        fields of the target task template. If the target template has a required field, the task must have a
        corresponding reference with a matching name and compatible type. The following task template field types map to
        reference types: TEXT, TEXT_AREA, BOOLEAN, and SINGLE_SELECT map to references of type STRING. NUMBER maps to
        references of type NUMBER. DATE_TIME maps to references of type DATE. URL maps to references of type URL. EMAIL
        maps to references of type EMAIL. References corresponding to TEXT fields must be fewer than 512 characters.
        TEXT_ARE

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException;
                PropertyValidationException LimitExceededException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``InvalidRequestException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | LimitExceededException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.update_contact_task_template(body=body, request_options=request_options))

    def update_participant_authentication(
        self,
        *,
        body: (
            ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Instructs Connect Customer to resume the authentication process. The subsequent actions depend on the request
        body contents: If a code is provided: Connect retrieves the identity information from Amazon Cognito and imports
        it into Connect Customer Profiles. If an error is provided: The error branch of the Authenticate Customer block
        is executed. The API returns a success response to acknowledge the request. However, the interaction and
        exchange of identity information occur asynchronously after the response is returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_participant_authentication(body=body, request_options=request_options)
        )

    def update_participant_role_config(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates timeouts for when human chat participants are to be considered idle, and when agents are
        automatically disconnected from a chat due to idleness. You can set four timers: Customer idle timeout Customer
        auto-disconnect timeout Agent idle timeout Agent auto-disconnect timeout For more information about how chat
        timeouts work, see Set up chat timeouts for human participants.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_participant_role_config(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ContactsWithRawResponse:
        return self._with_raw_response


class AsyncContacts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactsWithRawResponse(client, server, auth)

    async def batch_put_contact(
        self,
        instance_id: str,
        *,
        body: ContactBatchRequest | ContactBatchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchPutContactResponse:
        """Only the Connect Customer outbound campaigns service principal is allowed to assume a role in your account
        and call this API. Allows you to create a batch of contacts in Connect Customer. The outbound campaigns
        capability ingests dial requests via the PutDialRequestBatch API. It then uses BatchPutContact to create
        contacts corresponding to those dial requests. If agents are available, the dial requests are dialed out, which
        results in a voice call. The resulting voice call uses the same contactId that was created by BatchPutContact.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_put_contact(instance_id, body=body, request_options=request_options)
        )

    async def create_contact(
        self,
        *,
        body: ContactCreateContactRequest | ContactCreateContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContactResponse:
        """Only the VOICE, EMAIL, and TASK channels are supported. For VOICE: The supported initiation method is
        TRANSFER. The contacts created with this initiation method have a subtype connect:ExternalAudio. For EMAIL: The
        supported initiation methods are OUTBOUND, AGENT_REPLY, and FLOW. For TASK: The supported initiation method is
        API. Contacts created with this API have a sub-type of connect:ExternalTask. Creates a new VOICE, EMAIL, or TASK
        contact. After a contact is created, you can move it to the desired state by using the InitiateAs parameter.
        While you can use API to create task contacts that are in the COMPLETED state, you must contact Amazon Web
        Services Support before using it for bulk import use cases. Bulk import causes your requests to be throttled or
        fail if your CreateContact limits aren't high enough.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; IdempotencyException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.create_contact(body=body, request_options=request_options))

    async def create_participant(
        self,
        *,
        body: ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateParticipantResponse:
        """Adds a new participant into an on-going chat contact or webRTC call. For more information, see Customize chat
        flow experiences by integrating custom participants or Enable multi-user web, in-app, and video calling.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServiceException InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidRequestException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.create_participant(body=body, request_options=request_options))

    async def create_persistent_contact_association(
        self,
        instance_id: str,
        initial_contact_id: str,
        *,
        body: ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePersistentContactAssociationResponse:
        """Enables rehydration of chats for the lifespan of a contact. For more information about chat rehydration, see
        Enable persistent chat in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            initial_contact_id: This is the contactId of the current contact that the CreatePersistentContactAssociation
                API is being called from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_persistent_contact_association(
                instance_id, initial_contact_id, body=body, request_options=request_options
            ),
        )

    async def delete_contact_data(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactDeleteRequest | ContactDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified fields containing personally identifiable information (PII) from a contact in the
        specified Connect Customer instance. We redact PII (such as customer endpoints, additional email recipients, and
        the email subject) from the contact and its associated contact trace record (CTR). The contact must be in a
        terminated state. This deletion is permanent and cannot be undone. Performing this operation permanently deletes
        the specified PII. There is no retention period; you cannot recover the data after deletion. We remove only the
        fields that Connect Customer identifies and stores as PII. Any PII that you place in fields outside the scope of
        this operation remains your responsibility to remove.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. You can delete PII only from a contact that has been disconnected
                (is in a terminated state).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContactNotTerminatedException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | ContactNotTerminatedException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_data(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    async def describe_contact(
        self, instance_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeContactResponse:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        contact. Use cases Following are common uses cases for this API: Retrieve contact information such as the
        caller's phone number and the specific number the caller dialed to integrate into custom monitoring or custom
        agent experience solutions. Detect when a customer chat session disconnects due to a network issue on the
        agent's end. Use the DisconnectReason field in the ContactTraceRecord to detect this event and then re-queue the
        chat for followup. Identify after contact work (ACW) duration and call recordings information when a COMPLETED
        event is received by using the contact event stream. Important things to know SystemEndpoint is not populated
        for contacts with initiation method of MONITOR, QUEUE_TRANSFER, or CALLBACK Contact information remains
        available in Connect Customer for 24 months from the InitiationTimestamp, and then it is deleted. Only contact
        information that is available in Connect Customer is returned by this API. Endpoints: See Connect Customer
        endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_contact(instance_id, contact_id, request_options=request_options)
        )

    async def dismiss_user_contact(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersContactRequest | UsersContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Dismisses contacts from an agent’s CCP and returns the agent to an available state, which allows the agent to
        receive a new routed contact. Contacts can only be dismissed if they are in a MISSED, ERROR, ENDED, or REJECTED
        state in the Agent Event Stream.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.dismiss_user_contact(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    async def get_contact_attributes(
        self, instance_id: str, initial_contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetContactAttributesResponse:
        """Retrieves the contact attributes for the specified contact.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            initial_contact_id: The identifier of the initial contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_attributes(
                instance_id, initial_contact_id, request_options=request_options
            ),
        )

    async def list_associated_contacts(
        self,
        instance_id: str,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAssociatedContactsResponse:
        """Provides information about contact tree, a list of associated contacts with a unique identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_associated_contacts(
                instance_id, contact_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_contact_references(
        self,
        instance_id: str,
        contact_id: str,
        reference_types: list[ReferenceTypeOrStr],
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContactReferencesResponse:
        """This API is in preview release for Connect Customer and is subject to change. For the specified
        referenceTypes, returns a list of references associated with the contact. References are links to documents that
        are related to a contact, such as emails, attachments, or URLs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the initial contact.
            reference_types: The type of reference.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set, because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_references(
                instance_id, contact_id, reference_types, next_token=next_token, request_options=request_options
            ),
        )

    async def list_realtime_contact_analysis_segments_v2(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRealtimeContactAnalysisSegmentsV2Response:
        """Provides a list of analysis segments for a real-time chat analysis session. This API supports CHAT channels
        only. This API does not support VOICE. If you attempt to use it for VOICE, an InvalidRequestException occurs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException
                OutputTypeNotFoundException; ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidRequestException | AccessDeniedException | OutputTypeNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_realtime_contact_analysis_segments_v2(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    async def monitor_contact(
        self,
        *,
        body: ContactMonitorRequest | ContactMonitorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MonitorContactResponse:
        """Initiates silent monitoring of a contact. The Contact Control Panel (CCP) of the user specified by userId
        will be set to silent monitoring mode on the contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(await self._with_raw_response.monitor_contact(body=body, request_options=request_options))

    async def pause_contact(
        self,
        *,
        body: ContactPauseRequest | ContactPauseRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Pauses an ongoing task or email contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.pause_contact(body=body, request_options=request_options))

    async def resume_contact(
        self,
        *,
        body: ContactResumeRequest | ContactResumeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Resumes a task or email contact in a paused state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.resume_contact(body=body, request_options=request_options))

    async def resume_contact_recording(
        self,
        *,
        body: ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """When a contact is being recorded, and the recording has been suspended using SuspendContactRecording, this
        API resumes recording whatever recording is selected in the flow configuration: call, screen, or both. If only
        call recording or only screen recording is enabled, then it would resume. Voice and screen recordings are
        supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidActiveRegionException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.resume_contact_recording(body=body, request_options=request_options)
        )

    async def search_contacts(
        self,
        *,
        body: SearchContactsRequest | SearchContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchContactsResponse:
        """Searches contacts in an Connect Customer instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.search_contacts(body=body, request_options=request_options))

    async def start_assistant_contact(
        self,
        *,
        body: ContactAssistantRequest | ContactAssistantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAssistantContactResponse:
        """Starts a chat contact with an AI agent. Use the returned ParticipantToken with the
        CreateParticipantConnection operation. For more information about chat, see the following topics in the Connect
        Customer Administrator Guide: Concepts: Web and mobile messaging capabilities in Connect Customer Connect
        Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | LimitExceededException
                | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.start_assistant_contact(body=body, request_options=request_options))

    async def start_chat_contact(
        self,
        *,
        body: ContactChatRequest | ContactChatRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartChatContactResponse:
        """Initiates a flow to start a new chat for the customer. Response of this API provides a token required to
        obtain credentials from the CreateParticipantConnection API in the Connect Customer Participant Service. When a
        new chat contact is successfully created, clients must subscribe to the participant’s connection for the created
        chat within 5 minutes. This is achieved by invoking CreateParticipantConnection with WEBSOCKET and
        CONNECTION_CREDENTIALS. To receive connection information directly in the response, set ConnectionTypes on the
        request. To initiate real-time message streaming when the chat is created, set ChatStreamingConfiguration on the
        request. Both parameters are optional. A 429 error occurs in the following situations: API rate limit is
        exceeded. API TPS throttling returns a TooManyRequests exception. The quota for concurrent active chats is
        exceeded. Active chat throttling returns a LimitExceededException. If you use the ChatDurationInMinutes
        parameter and receive a 400 error, your account may not support the ability to configure custom chat durations.
        For more information, contact Amazon Web Services Support. For more information about chat, see the following
        topics in

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException LimitExceededException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.start_chat_contact(body=body, request_options=request_options))

    async def start_contact_conversational_analytics_job(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartContactConversationalAnalyticsJobResponse:
        """Starts a Contact Lens post-call analytics job for the specified contact. This API runs Conversational
        Analytics post-contact analysis on a voice recording that is already attached to the contact, generating
        transcription, sentiment analysis, redaction, and summarization results based on the provided configuration. A
        voice recording must already be attached to the contact before calling this API. Use CreateAttachedFile to
        attach a recording from an S3 source URI. For example, you can call CreateContact, then CreateAttachedFile, then
        StartContactConversationalAnalyticsJob to create a contact, attach a recording, and run post-call analytics.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | IdempotencyException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_contact_conversational_analytics_job(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    async def start_contact_media_processing(
        self,
        *,
        body: ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Enables in-flight message processing for an ongoing chat session. Message processing will stay active for the
        rest of the chat, even if an individual contact segment ends.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_contact_media_processing(body=body, request_options=request_options)
        )

    async def start_contact_recording(
        self,
        *,
        body: ContactStartRecordingRequest | ContactStartRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts recording the contact: If the API is called before the agent joins the call, recording starts when the
        agent joins the call. If the API is called after the agent joins the call, recording starts at the time of the
        API call. StartContactRecording is a one-time action. For example, if you use StopContactRecording to stop
        recording an ongoing call, you can't use StartContactRecording to restart it. For scenarios where the recording
        has started and you want to suspend and resume it, such as when collecting sensitive information (for example, a
        credit card number), use SuspendContactRecording and ResumeContactRecording. You can use this API to override
        the recording behavior configured in the Set recording behavior block. Only voice recordings are supported at
        this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ``error`` is ``InvalidActiveRegionException |
                ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.start_contact_recording(body=body, request_options=request_options))

    async def start_contact_streaming(
        self,
        *,
        body: ContactStartStreamingRequest | ContactStartStreamingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartContactStreamingResponse:
        """Initiates real-time message streaming for a new chat contact. For more information about message streaming,
        see Enable real-time chat message streaming in the Connect Customer Administrator Guide. For more information
        about chat, see the following topics in the Connect Customer Administrator Guide: Concepts: Web and mobile
        messaging capabilities in Connect Customer Connect Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException LimitExceededException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.start_contact_streaming(body=body, request_options=request_options))

    async def start_email_contact(
        self,
        *,
        body: ContactEmailRequest | ContactEmailRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartEmailContactResponse:
        """Creates an inbound email contact and initiates a flow to start the email contact for the customer. Response
        of this API provides the ContactId of the email contact created.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_email_contact(body=body, request_options=request_options))

    async def start_outbound_chat_contact(
        self,
        *,
        body: ContactOutboundChatRequest | ContactOutboundChatRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartOutboundChatContactResponse:
        """Initiates a new outbound SMS or WhatsApp contact to a customer. Response of this API provides the ContactId
        of the outbound SMS or WhatsApp contact created. SourceEndpoint only supports Endpoints with
        CONNECT_PHONENUMBER_ARN as Type and DestinationEndpoint only supports Endpoints with TELEPHONE_NUMBER as Type.
        ContactFlowId initiates the flow to manage the new contact created. This API can be used to initiate outbound
        SMS or WhatsApp contacts for an agent, or it can also deflect an ongoing contact to an outbound SMS or WhatsApp
        contact by using the StartOutboundChatContact Flow Action. For more information about using SMS or WhatsApp in
        Connect Customer, see the following topics in the Connect Customer Administrator Guide: Set up SMS messaging
        Request an SMS-enabled phone number through Amazon Web Services End User Messaging SMS Set up WhatsApp Business
        messaging

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidRequestException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_outbound_chat_contact(body=body, request_options=request_options)
        )

    async def start_outbound_email_contact(
        self,
        *,
        body: ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartOutboundEmailContactResponse:
        """Initiates a flow to send an agent reply or outbound email contact (created from the CreateContact API) to a
        customer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_outbound_email_contact(body=body, request_options=request_options)
        )

    async def start_outbound_voice_contact(
        self,
        *,
        body: ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartOutboundVoiceContactResponse:
        """Places an outbound call to a contact, and then initiates the flow. It performs the actions in the flow that's
        specified (in ContactFlowId). Agents do not initiate the outbound API, which means that they do not dial the
        contact. If the flow places an outbound call to a contact, and then puts the contact in queue, the call is then
        routed to the agent, like any other inbound case. Dialing timeout for this operation can be configured with the
        “RingTimeoutInSeconds” parameter. If not specified, the default dialing timeout will be 60 seconds which means
        if the call is not connected within 60 seconds, it fails. UK numbers with a 447 prefix are not allowed by
        default. Before you can dial these UK mobile numbers, you must submit a service quota increase request. For more
        information, see Connect Customer Service Quotas in the Connect Customer Administrator Guide. Campaign calls are
        not allowed by default. Before you can make a call with TrafficType = CAMPAIGN, you must submit a service quota
        increase request to the quota Connect Customer campaigns. For Preview dialing mode, only the Amazon Connect
        outbound campaigns service principal is allowed to assume a role in your account and call this

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DestinationNotAllowedException; OutboundContactNotPermittedException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException ResourceNotFoundException
                ``error`` is ``InvalidParameterException | DestinationNotAllowedException | ResourceNotFoundException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_outbound_voice_contact(body=body, request_options=request_options)
        )

    async def start_screen_sharing(
        self,
        *,
        body: ContactScreenSharingRequest | ContactScreenSharingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts screen sharing for a contact. For more information about screen sharing, see Set up in-app, web, video
        calling, and screen sharing capabilities in the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_screen_sharing(body=body, request_options=request_options))

    async def start_task_contact(
        self,
        *,
        body: ContactTaskRequest | ContactTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartTaskContactResponse:
        """Initiates a flow to start a new task contact. For more information about task contacts, see Concepts: Tasks
        in Connect Customer in the Connect Customer Administrator Guide. When using PreviousContactId and
        RelatedContactId input parameters, note the following: PreviousContactId Any updates to user-defined task
        contact attributes on any contact linked through the same PreviousContactId will affect every contact in the
        chain. There can be a maximum of 12 linked task contacts in a chain. That is, 12 task contacts can be created
        that share the same PreviousContactId. RelatedContactId Copies contact attributes from the related task contact
        to the new contact. Any update on attributes in a new task contact does not update attributes on previous
        contact. There’s no limit on the number of task contacts that can be created that use the same RelatedContactId.
        In addition, when calling StartTaskContact include only one of these parameters: ContactFlowID, QuickConnectID,
        or TaskTemplateID. Only one parameter is required as long as the task template has a flow configured to run it.
        If more than one parameter is specified, or only the TaskTemplateID is specified but it does not have a flow
        confi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.start_task_contact(body=body, request_options=request_options))

    async def start_web_rtc_contact(
        self,
        *,
        body: ContactWebrtcRequest | ContactWebrtcRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartWebRtcContactResponse:
        """Places an inbound in-app, web, or video call to a contact, and then initiates the flow. It performs the
        actions in the flow that are specified (in ContactFlowId) and present in the Connect Customer instance
        (specified as InstanceId).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | LimitExceededException | InternalServiceException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_web_rtc_contact(body=body, request_options=request_options))

    async def stop_contact(
        self,
        *,
        body: ContactStopRequest | ContactStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Ends the specified contact. Use this API to stop queued callbacks. It does not work for voice contacts that
        use the following initiation methods: DISCONNECT TRANSFER QUEUE_TRANSFER EXTERNAL_OUTBOUND MONITOR Chat and task
        contacts can be terminated in any state, regardless of initiation method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ContactNotFoundException InternalServiceException InvalidActiveRegionException;
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ``error`` is
                ``InvalidActiveRegionException | ResourceNotFoundException | ContactNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.stop_contact(body=body, request_options=request_options))

    async def stop_contact_media_processing(
        self,
        *,
        body: ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops in-flight message processing for an ongoing chat session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException ResourceNotFoundException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | LimitExceededException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.stop_contact_media_processing(body=body, request_options=request_options)
        )

    async def stop_contact_recording(
        self,
        *,
        body: ContactStopRecordingRequest | ContactStopRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Stops recording a call when a contact is being recorded. StopContactRecording is a one-time action. If you
        use StopContactRecording to stop recording an ongoing call, you can't use StartContactRecording to restart it.
        For scenarios where the recording has started and you want to suspend it for sensitive information (for example,
        to collect a credit card number), and then restart it, use SuspendContactRecording and ResumeContactRecording.
        Only voice recordings are supported at this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidActiveRegionException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.stop_contact_recording(body=body, request_options=request_options))

    async def stop_contact_streaming(
        self,
        *,
        body: ContactStopStreamingRequest | ContactStopStreamingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Ends message streaming on a specified contact. To restart message streaming on that contact, call the
        StartContactStreaming API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.stop_contact_streaming(body=body, request_options=request_options))

    async def suspend_contact_recording(
        self,
        *,
        body: ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """When a contact is being recorded, this API suspends recording whatever is selected in the flow configuration:
        call (IVR or agent), screen, or both. If only call recording or only screen recording is enabled, then it would
        be suspended. For example, you might suspend the screen recording while collecting sensitive information, such
        as a credit card number. Then use ResumeContactRecording to restart recording the screen. The period of time
        that the recording is suspended is filled with silence in the final recording. Voice (IVR, agent) and screen
        recordings are supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidRequestException
                ResourceNotFoundException ``error`` is ``InvalidActiveRegionException | ResourceNotFoundException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.suspend_contact_recording(body=body, request_options=request_options)
        )

    async def tag_contact(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds the specified tags to the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidActiveRegionException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.tag_contact(body=body, request_options=request_options))

    async def transfer_contact(
        self,
        *,
        body: ContactTransferRequest | ContactTransferRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TransferContactResponse:
        """Transfers TASK or EMAIL contacts from one agent or queue to another agent or queue at any point after a
        contact is created. You can transfer a contact to another queue by providing the flow which orchestrates the
        contact to the destination queue. This gives you more control over contact handling and helps you adhere to the
        service level agreement (SLA) guaranteed to your customers. Note the following requirements: Transfer is only
        supported for TASK and EMAIL contacts. Do not use both QueueId and UserId in the same call. The following flow
        types are supported: Inbound flow, Transfer to agent flow, and Transfer to queue flow. The TransferContact API
        can be called only on active contacts. A contact cannot be transferred more than 11 times.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidRequestException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | IdempotencyException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(await self._with_raw_response.transfer_contact(body=body, request_options=request_options))

    async def untag_contact(
        self,
        contact_id: str,
        instance_id: str,
        tag_keys: list[str],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified tags from the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            contact_id: The identifier of the contact in this instance of Connect Customer.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            tag_keys: A list of tag keys. Existing tags on the contact whose keys are members of this list will be
                removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidActiveRegionException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_contact(
                contact_id, instance_id, tag_keys, request_options=request_options
            ),
        )

    async def update_contact(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """This API is in preview release for Connect Customer and is subject to change. Adds or updates user-defined
        contact information associated with the specified contact. At least one field to be updated must be present in
        the request. You can add or update user-defined contact information for both ongoing and completed contacts.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. This is the identifier of the contact associated with the first
                interaction with your contact center.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidActiveRegionException;
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidActiveRegionException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    async def update_contact_attributes(
        self,
        *,
        body: ContactAttributesRequest | ContactAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates user-defined contact attributes associated with the specified contact. You can create or
        update user-defined attributes for both ongoing and completed contacts. For example, while the call is active,
        you can update the customer's name or the reason the customer called. You can add notes about steps that the
        agent took during the call that display to the next agent that takes the call. You can also update attributes
        for a contact using data from your CRM application and save the data with the contact in Connect Customer. You
        could also flag calls for additional analysis, such as legal review or to identify abusive callers. Contact
        attributes are available in Connect Customer for 24 months, and are then deleted. For information about contact
        record retention and the maximum size of the contact record attributes section, see Feature specifications in
        the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidActiveRegionException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ``error`` is ``InvalidActiveRegionException |
                ResourceNotFoundException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_attributes(body=body, request_options=request_options)
        )

    async def update_contact_schedule(
        self,
        *,
        body: ContactScheduleRequest | ContactScheduleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the scheduled time of a task contact that is already scheduled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                LimitExceededException; ThrottlingException ResourceNotFoundException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.update_contact_schedule(body=body, request_options=request_options))

    async def update_contact_task_template(
        self,
        *,
        body: ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the task template association on an existing task contact. You can update the task template on a
        contact before assignment to support tasks that are created without a template (for example Rules or disconnect
        flows) or change the agent interaction form to represent the latest task data (for example an initial request
        that was submitted as a refund gets updated to an account cancellation and requires a new template). This
        operation can only be used with task contacts that are in progress and not connected to an agent. A task
        template can be updated a maximum of 5 times per contact. The task's references must be compatible with the
        fields of the target task template. If the target template has a required field, the task must have a
        corresponding reference with a matching name and compatible type. The following task template field types map to
        reference types: TEXT, TEXT_AREA, BOOLEAN, and SINGLE_SELECT map to references of type STRING. NUMBER maps to
        references of type NUMBER. DATE_TIME maps to references of type DATE. URL maps to references of type URL. EMAIL
        maps to references of type EMAIL. References corresponding to TEXT fields must be fewer than 512 characters.
        TEXT_ARE

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException;
                PropertyValidationException LimitExceededException ResourceNotFoundException
                ServiceQuotaExceededException ``error`` is ``InvalidRequestException | ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | LimitExceededException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_task_template(body=body, request_options=request_options)
        )

    async def update_participant_authentication(
        self,
        *,
        body: (
            ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Instructs Connect Customer to resume the authentication process. The subsequent actions depend on the request
        body contents: If a code is provided: Connect retrieves the identity information from Amazon Cognito and imports
        it into Connect Customer Profiles. If an error is provided: The error branch of the Authenticate Customer block
        is executed. The API returns a success response to acknowledge the request. However, the interaction and
        exchange of identity information occur asynchronously after the response is returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_participant_authentication(body=body, request_options=request_options)
        )

    async def update_participant_role_config(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates timeouts for when human chat participants are to be considered idle, and when agents are
        automatically disconnected from a chat due to idleness. You can set four timers: Customer idle timeout Customer
        auto-disconnect timeout Agent idle timeout Agent auto-disconnect timeout For more information about how chat
        timeouts work, see Set up chat timeouts for human participants.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_participant_role_config(
                instance_id, contact_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactsWithRawResponse:
        return self._with_raw_response


class ContactsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_put_contact(
        self,
        instance_id: str,
        *,
        body: ContactBatchRequest | ContactBatchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutContactResponse, BatchPutContactErrorBody]:
        """Only the Connect Customer outbound campaigns service principal is allowed to assume a role in your account
        and call this API. Allows you to create a batch of contacts in Connect Customer. The outbound campaigns
        capability ingests dial requests via the PutDialRequestBatch API. It then uses BatchPutContact to create
        contacts corresponding to those dial requests. If agents are available, the dial requests are dialed out, which
        results in a voice call. The resulting voice call uses the same contactId that was created by BatchPutContact.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/batch/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactBatchRequest | ContactBatchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchPutContactResponse],
            error_mapper=batch_put_contact_error_mapper,
            request_options=request_options,
        )

    def create_contact(
        self,
        *,
        body: ContactCreateContactRequest | ContactCreateContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactResponse, CreateContactErrorBody]:
        """Only the VOICE, EMAIL, and TASK channels are supported. For VOICE: The supported initiation method is
        TRANSFER. The contacts created with this initiation method have a subtype connect:ExternalAudio. For EMAIL: The
        supported initiation methods are OUTBOUND, AGENT_REPLY, and FLOW. For TASK: The supported initiation method is
        API. Contacts created with this API have a sub-type of connect:ExternalTask. Creates a new VOICE, EMAIL, or TASK
        contact. After a contact is created, you can move it to the desired state by using the InitiateAs parameter.
        While you can use API to create task contacts that are in the COMPLETED state, you must contact Amazon Web
        Services Support before using it for bulk import use cases. Bulk import causes your requests to be throttled or
        fail if your CreateContact limits aren't high enough.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/create-contact"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactCreateContactRequest | ContactCreateContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContactResponse],
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    def create_participant(
        self,
        *,
        body: ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateParticipantResponse, CreateParticipantErrorBody]:
        """Adds a new participant into an on-going chat contact or webRTC call. For more information, see Customize chat
        flow experiences by integrating custom participants or Enable multi-user web, in-app, and video calling.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/create-participant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateParticipantResponse],
            error_mapper=create_participant_error_mapper,
            request_options=request_options,
        )

    def create_persistent_contact_association(
        self,
        instance_id: str,
        initial_contact_id: str,
        *,
        body: ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePersistentContactAssociationResponse, CreatePersistentContactAssociationErrorBody]:
        """Enables rehydration of chats for the lifespan of a contact. For more information about chat rehydration, see
        Enable persistent chat in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            initial_contact_id: This is the contactId of the current contact that the CreatePersistentContactAssociation
                API is being called from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/contact/persistent-contact-association/{InstanceId}/{InitialContactId}"
            ),
            path_params=[param[str]("InstanceId", instance_id), param[str]("InitialContactId", initial_contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePersistentContactAssociationResponse],
            error_mapper=create_persistent_contact_association_error_mapper,
            request_options=request_options,
        )

    def delete_contact_data(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactDeleteRequest | ContactDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactDataErrorBody]:
        """Deletes the specified fields containing personally identifiable information (PII) from a contact in the
        specified Connect Customer instance. We redact PII (such as customer endpoints, additional email recipients, and
        the email subject) from the contact and its associated contact trace record (CTR). The contact must be in a
        terminated state. This deletion is permanent and cannot be undone. Performing this operation permanently deletes
        the specified PII. There is no retention period; you cannot recover the data after deletion. We remove only the
        fields that Connect Customer identifies and stores as PII. Any PII that you place in fields outside the scope of
        this operation remains your responsibility to remove.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. You can delete PII only from a contact that has been disconnected
                (is in a terminated state).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/delete/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactDeleteRequest | ContactDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_data_error_mapper,
            request_options=request_options,
        )

    def describe_contact(
        self, instance_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactResponse, DescribeContactErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        contact. Use cases Following are common uses cases for this API: Retrieve contact information such as the
        caller's phone number and the specific number the caller dialed to integrate into custom monitoring or custom
        agent experience solutions. Detect when a customer chat session disconnects due to a network issue on the
        agent's end. Use the DisconnectReason field in the ContactTraceRecord to detect this event and then re-queue the
        chat for followup. Identify after contact work (ACW) duration and call recordings information when a COMPLETED
        event is received by using the contact event stream. Important things to know SystemEndpoint is not populated
        for contacts with initiation method of MONITOR, QUEUE_TRANSFER, or CALLBACK Contact information remains
        available in Connect Customer for 24 months from the InitiationTimestamp, and then it is deleted. Only contact
        information that is available in Connect Customer is returned by this API. Endpoints: See Connect Customer
        endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeContactResponse],
            error_mapper=describe_contact_error_mapper,
            request_options=request_options,
        )

    def dismiss_user_contact(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersContactRequest | UsersContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DismissUserContactErrorBody]:
        """Dismisses contacts from an agent’s CCP and returns the agent to an available state, which allows the agent to
        receive a new routed contact. Contacts can only be dismissed if they are in a MISSED, ERROR, ENDED, or REJECTED
        state in the Agent Event Stream.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/contact"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersContactRequest | UsersContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=dismiss_user_contact_error_mapper,
            request_options=request_options,
        )

    def get_contact_attributes(
        self, instance_id: str, initial_contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetContactAttributesResponse, GetContactAttributesErrorBody]:
        """Retrieves the contact attributes for the specified contact.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            initial_contact_id: The identifier of the initial contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/attributes/{InstanceId}/{InitialContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("InitialContactId", initial_contact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetContactAttributesResponse],
            error_mapper=get_contact_attributes_error_mapper,
            request_options=request_options,
        )

    def list_associated_contacts(
        self,
        instance_id: str,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedContactsResponse, ListAssociatedContactsErrorBody]:
        """Provides information about contact tree, a list of associated contacts with a unique identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/associated/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str]("contactId", contact_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAssociatedContactsResponse],
            error_mapper=list_associated_contacts_error_mapper,
            request_options=request_options,
        )

    def list_contact_references(
        self,
        instance_id: str,
        contact_id: str,
        reference_types: list[ReferenceTypeOrStr],
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactReferencesResponse, ListContactReferencesErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. For the specified
        referenceTypes, returns a list of references associated with the contact. References are links to documents that
        are related to a contact, such as emails, attachments, or URLs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the initial contact.
            reference_types: The type of reference.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set, because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/references/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            query_params=[
                param[list[ReferenceTypeOrStr]]("referenceTypes", reference_types),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContactReferencesResponse],
            error_mapper=list_contact_references_error_mapper,
            request_options=request_options,
        )

    def list_realtime_contact_analysis_segments_v2(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRealtimeContactAnalysisSegmentsV2Response, ListRealtimeContactAnalysisSegmentsV2ErrorBody]:
        """Provides a list of analysis segments for a real-time chat analysis session. This API supports CHAT channels
        only. This API does not support VOICE. If you attempt to use it for VOICE, an InvalidRequestException occurs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/list-real-time-analysis-segments-v2/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRealtimeContactAnalysisSegmentsV2Response],
            error_mapper=list_realtime_contact_analysis_segments_v2_error_mapper,
            request_options=request_options,
        )

    def monitor_contact(
        self,
        *,
        body: ContactMonitorRequest | ContactMonitorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MonitorContactResponse, MonitorContactErrorBody]:
        """Initiates silent monitoring of a contact. The Contact Control Panel (CCP) of the user specified by userId
        will be set to silent monitoring mode on the contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/monitor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactMonitorRequest | ContactMonitorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MonitorContactResponse],
            error_mapper=monitor_contact_error_mapper,
            request_options=request_options,
        )

    def pause_contact(
        self,
        *,
        body: ContactPauseRequest | ContactPauseRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PauseContactErrorBody]:
        """Pauses an ongoing task or email contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/pause"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactPauseRequest | ContactPauseRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=pause_contact_error_mapper,
            request_options=request_options,
        )

    def resume_contact(
        self,
        *,
        body: ContactResumeRequest | ContactResumeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResumeContactErrorBody]:
        """Resumes a task or email contact in a paused state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/resume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactResumeRequest | ContactResumeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=resume_contact_error_mapper,
            request_options=request_options,
        )

    def resume_contact_recording(
        self,
        *,
        body: ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResumeContactRecordingErrorBody]:
        """When a contact is being recorded, and the recording has been suspended using SuspendContactRecording, this
        API resumes recording whatever recording is selected in the flow configuration: call, screen, or both. If only
        call recording or only screen recording is enabled, then it would resume. Voice and screen recordings are
        supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/resume-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=resume_contact_recording_error_mapper,
            request_options=request_options,
        )

    def search_contacts(
        self,
        *,
        body: SearchContactsRequest | SearchContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchContactsResponse, SearchContactsErrorBody]:
        """Searches contacts in an Connect Customer instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/search-contacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SearchContactsRequest | SearchContactsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchContactsResponse],
            error_mapper=search_contacts_error_mapper,
            request_options=request_options,
        )

    def start_assistant_contact(
        self,
        *,
        body: ContactAssistantRequest | ContactAssistantRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAssistantContactResponse, StartAssistantContactErrorBody]:
        """Starts a chat contact with an AI agent. Use the returned ParticipantToken with the
        CreateParticipantConnection operation. For more information about chat, see the following topics in the Connect
        Customer Administrator Guide: Concepts: Web and mobile messaging capabilities in Connect Customer Connect
        Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/assistant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactAssistantRequest | ContactAssistantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAssistantContactResponse],
            error_mapper=start_assistant_contact_error_mapper,
            request_options=request_options,
        )

    def start_chat_contact(
        self,
        *,
        body: ContactChatRequest | ContactChatRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartChatContactResponse, StartChatContactErrorBody]:
        """Initiates a flow to start a new chat for the customer. Response of this API provides a token required to
        obtain credentials from the CreateParticipantConnection API in the Connect Customer Participant Service. When a
        new chat contact is successfully created, clients must subscribe to the participant’s connection for the created
        chat within 5 minutes. This is achieved by invoking CreateParticipantConnection with WEBSOCKET and
        CONNECTION_CREDENTIALS. To receive connection information directly in the response, set ConnectionTypes on the
        request. To initiate real-time message streaming when the chat is created, set ChatStreamingConfiguration on the
        request. Both parameters are optional. A 429 error occurs in the following situations: API rate limit is
        exceeded. API TPS throttling returns a TooManyRequests exception. The quota for concurrent active chats is
        exceeded. Active chat throttling returns a LimitExceededException. If you use the ChatDurationInMinutes
        parameter and receive a 400 error, your account may not support the ability to configure custom chat durations.
        For more information, contact Amazon Web Services Support. For more information about chat, see the following
        topics in

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/chat"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactChatRequest | ContactChatRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartChatContactResponse],
            error_mapper=start_chat_contact_error_mapper,
            request_options=request_options,
        )

    def start_contact_conversational_analytics_job(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartContactConversationalAnalyticsJobResponse, StartContactConversationalAnalyticsJobErrorBody]:
        """Starts a Contact Lens post-call analytics job for the specified contact. This API runs Conversational
        Analytics post-contact analysis on a voice recording that is already attached to the contact, generating
        transcription, sentiment analysis, redaction, and summarization results based on the provided configuration. A
        voice recording must already be attached to the contact before calling this API. Use CreateAttachedFile to
        attach a recording from an S3 source URI. For example, you can call CreateContact, then CreateAttachedFile, then
        StartContactConversationalAnalyticsJob to create a contact, attach a recording, and run post-call analytics.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-conversational-analytics-job/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartContactConversationalAnalyticsJobResponse],
            error_mapper=start_contact_conversational_analytics_job_error_mapper,
            request_options=request_options,
        )

    def start_contact_media_processing(
        self,
        *,
        body: ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartContactMediaProcessingErrorBody]:
        """Enables in-flight message processing for an ongoing chat session. Message processing will stay active for the
        rest of the chat, even if an individual contact segment ends.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-contact-media-processing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_contact_media_processing_error_mapper,
            request_options=request_options,
        )

    def start_contact_recording(
        self,
        *,
        body: ContactStartRecordingRequest | ContactStartRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartContactRecordingErrorBody]:
        """Starts recording the contact: If the API is called before the agent joins the call, recording starts when the
        agent joins the call. If the API is called after the agent joins the call, recording starts at the time of the
        API call. StartContactRecording is a one-time action. For example, if you use StopContactRecording to stop
        recording an ongoing call, you can't use StartContactRecording to restart it. For scenarios where the recording
        has started and you want to suspend and resume it, such as when collecting sensitive information (for example, a
        credit card number), use SuspendContactRecording and ResumeContactRecording. You can use this API to override
        the recording behavior configured in the Set recording behavior block. Only voice recordings are supported at
        this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStartRecordingRequest | ContactStartRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_contact_recording_error_mapper,
            request_options=request_options,
        )

    def start_contact_streaming(
        self,
        *,
        body: ContactStartStreamingRequest | ContactStartStreamingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartContactStreamingResponse, StartContactStreamingErrorBody]:
        """Initiates real-time message streaming for a new chat contact. For more information about message streaming,
        see Enable real-time chat message streaming in the Connect Customer Administrator Guide. For more information
        about chat, see the following topics in the Connect Customer Administrator Guide: Concepts: Web and mobile
        messaging capabilities in Connect Customer Connect Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-streaming"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStartStreamingRequest | ContactStartStreamingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartContactStreamingResponse],
            error_mapper=start_contact_streaming_error_mapper,
            request_options=request_options,
        )

    def start_email_contact(
        self,
        *,
        body: ContactEmailRequest | ContactEmailRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartEmailContactResponse, StartEmailContactErrorBody]:
        """Creates an inbound email contact and initiates a flow to start the email contact for the customer. Response
        of this API provides the ContactId of the email contact created.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/email"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactEmailRequest | ContactEmailRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartEmailContactResponse],
            error_mapper=start_email_contact_error_mapper,
            request_options=request_options,
        )

    def start_outbound_chat_contact(
        self,
        *,
        body: ContactOutboundChatRequest | ContactOutboundChatRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOutboundChatContactResponse, StartOutboundChatContactErrorBody]:
        """Initiates a new outbound SMS or WhatsApp contact to a customer. Response of this API provides the ContactId
        of the outbound SMS or WhatsApp contact created. SourceEndpoint only supports Endpoints with
        CONNECT_PHONENUMBER_ARN as Type and DestinationEndpoint only supports Endpoints with TELEPHONE_NUMBER as Type.
        ContactFlowId initiates the flow to manage the new contact created. This API can be used to initiate outbound
        SMS or WhatsApp contacts for an agent, or it can also deflect an ongoing contact to an outbound SMS or WhatsApp
        contact by using the StartOutboundChatContact Flow Action. For more information about using SMS or WhatsApp in
        Connect Customer, see the following topics in the Connect Customer Administrator Guide: Set up SMS messaging
        Request an SMS-enabled phone number through Amazon Web Services End User Messaging SMS Set up WhatsApp Business
        messaging

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/outbound-chat"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactOutboundChatRequest | ContactOutboundChatRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartOutboundChatContactResponse],
            error_mapper=start_outbound_chat_contact_error_mapper,
            request_options=request_options,
        )

    def start_outbound_email_contact(
        self,
        *,
        body: ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOutboundEmailContactResponse, StartOutboundEmailContactErrorBody]:
        """Initiates a flow to send an agent reply or outbound email contact (created from the CreateContact API) to a
        customer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/outbound-email"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartOutboundEmailContactResponse],
            error_mapper=start_outbound_email_contact_error_mapper,
            request_options=request_options,
        )

    def start_outbound_voice_contact(
        self,
        *,
        body: ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOutboundVoiceContactResponse, StartOutboundVoiceContactErrorBody]:
        """Places an outbound call to a contact, and then initiates the flow. It performs the actions in the flow that's
        specified (in ContactFlowId). Agents do not initiate the outbound API, which means that they do not dial the
        contact. If the flow places an outbound call to a contact, and then puts the contact in queue, the call is then
        routed to the agent, like any other inbound case. Dialing timeout for this operation can be configured with the
        “RingTimeoutInSeconds” parameter. If not specified, the default dialing timeout will be 60 seconds which means
        if the call is not connected within 60 seconds, it fails. UK numbers with a 447 prefix are not allowed by
        default. Before you can dial these UK mobile numbers, you must submit a service quota increase request. For more
        information, see Connect Customer Service Quotas in the Connect Customer Administrator Guide. Campaign calls are
        not allowed by default. Before you can make a call with TrafficType = CAMPAIGN, you must submit a service quota
        increase request to the quota Connect Customer campaigns. For Preview dialing mode, only the Amazon Connect
        outbound campaigns service principal is allowed to assume a role in your account and call this

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/outbound-voice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartOutboundVoiceContactResponse],
            error_mapper=start_outbound_voice_contact_error_mapper,
            request_options=request_options,
        )

    def start_screen_sharing(
        self,
        *,
        body: ContactScreenSharingRequest | ContactScreenSharingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartScreenSharingErrorBody]:
        """Starts screen sharing for a contact. For more information about screen sharing, see Set up in-app, web, video
        calling, and screen sharing capabilities in the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/screen-sharing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactScreenSharingRequest | ContactScreenSharingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_screen_sharing_error_mapper,
            request_options=request_options,
        )

    def start_task_contact(
        self,
        *,
        body: ContactTaskRequest | ContactTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartTaskContactResponse, StartTaskContactErrorBody]:
        """Initiates a flow to start a new task contact. For more information about task contacts, see Concepts: Tasks
        in Connect Customer in the Connect Customer Administrator Guide. When using PreviousContactId and
        RelatedContactId input parameters, note the following: PreviousContactId Any updates to user-defined task
        contact attributes on any contact linked through the same PreviousContactId will affect every contact in the
        chain. There can be a maximum of 12 linked task contacts in a chain. That is, 12 task contacts can be created
        that share the same PreviousContactId. RelatedContactId Copies contact attributes from the related task contact
        to the new contact. Any update on attributes in a new task contact does not update attributes on previous
        contact. There’s no limit on the number of task contacts that can be created that use the same RelatedContactId.
        In addition, when calling StartTaskContact include only one of these parameters: ContactFlowID, QuickConnectID,
        or TaskTemplateID. Only one parameter is required as long as the task template has a flow configured to run it.
        If more than one parameter is specified, or only the TaskTemplateID is specified but it does not have a flow
        confi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTaskRequest | ContactTaskRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartTaskContactResponse],
            error_mapper=start_task_contact_error_mapper,
            request_options=request_options,
        )

    def start_web_rtc_contact(
        self,
        *,
        body: ContactWebrtcRequest | ContactWebrtcRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartWebRtcContactResponse, StartWebRtcContactErrorBody]:
        """Places an inbound in-app, web, or video call to a contact, and then initiates the flow. It performs the
        actions in the flow that are specified (in ContactFlowId) and present in the Connect Customer instance
        (specified as InstanceId).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/webrtc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactWebrtcRequest | ContactWebrtcRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartWebRtcContactResponse],
            error_mapper=start_web_rtc_contact_error_mapper,
            request_options=request_options,
        )

    def stop_contact(
        self,
        *,
        body: ContactStopRequest | ContactStopRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactErrorBody]:
        """Ends the specified contact. Use this API to stop queued callbacks. It does not work for voice contacts that
        use the following initiation methods: DISCONNECT TRANSFER QUEUE_TRANSFER EXTERNAL_OUTBOUND MONITOR Chat and task
        contacts can be terminated in any state, regardless of initiation method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStopRequest | ContactStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_contact_error_mapper,
            request_options=request_options,
        )

    def stop_contact_media_processing(
        self,
        *,
        body: ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactMediaProcessingErrorBody]:
        """Stops in-flight message processing for an ongoing chat session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop-contact-media-processing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_contact_media_processing_error_mapper,
            request_options=request_options,
        )

    def stop_contact_recording(
        self,
        *,
        body: ContactStopRecordingRequest | ContactStopRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactRecordingErrorBody]:
        """Stops recording a call when a contact is being recorded. StopContactRecording is a one-time action. If you
        use StopContactRecording to stop recording an ongoing call, you can't use StartContactRecording to restart it.
        For scenarios where the recording has started and you want to suspend it for sensitive information (for example,
        to collect a credit card number), and then restart it, use SuspendContactRecording and ResumeContactRecording.
        Only voice recordings are supported at this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStopRecordingRequest | ContactStopRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_contact_recording_error_mapper,
            request_options=request_options,
        )

    def stop_contact_streaming(
        self,
        *,
        body: ContactStopStreamingRequest | ContactStopStreamingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactStreamingErrorBody]:
        """Ends message streaming on a specified contact. To restart message streaming on that contact, call the
        StartContactStreaming API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop-streaming"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStopStreamingRequest | ContactStopStreamingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_contact_streaming_error_mapper,
            request_options=request_options,
        )

    def suspend_contact_recording(
        self,
        *,
        body: ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SuspendContactRecordingErrorBody]:
        """When a contact is being recorded, this API suspends recording whatever is selected in the flow configuration:
        call (IVR or agent), screen, or both. If only call recording or only screen recording is enabled, then it would
        be suspended. For example, you might suspend the screen recording while collecting sensitive information, such
        as a credit card number. Then use ResumeContactRecording to restart recording the screen. The period of time
        that the recording is suspended is filled with silence in the final recording. Voice (IVR, agent) and screen
        recordings are supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/suspend-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=suspend_contact_recording_error_mapper,
            request_options=request_options,
        )

    def tag_contact(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagContactErrorBody]:
        """Adds the specified tags to the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTagsRequest | ContactTagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_contact_error_mapper,
            request_options=request_options,
        )

    def transfer_contact(
        self,
        *,
        body: ContactTransferRequest | ContactTransferRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TransferContactResponse, TransferContactErrorBody]:
        """Transfers TASK or EMAIL contacts from one agent or queue to another agent or queue at any point after a
        contact is created. You can transfer a contact to another queue by providing the flow which orchestrates the
        contact to the destination queue. This gives you more control over contact handling and helps you adhere to the
        service level agreement (SLA) guaranteed to your customers. Note the following requirements: Transfer is only
        supported for TASK and EMAIL contacts. Do not use both QueueId and UserId in the same call. The following flow
        types are supported: Inbound flow, Transfer to agent flow, and Transfer to queue flow. The TransferContact API
        can be called only on active contacts. A contact cannot be transferred more than 11 times.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/transfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTransferRequest | ContactTransferRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TransferContactResponse],
            error_mapper=transfer_contact_error_mapper,
            request_options=request_options,
        )

    def untag_contact(
        self,
        contact_id: str,
        instance_id: str,
        tag_keys: list[str],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagContactErrorBody]:
        """Removes the specified tags from the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            contact_id: The identifier of the contact in this instance of Connect Customer.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            tag_keys: A list of tag keys. Existing tags on the contact whose keys are members of this list will be
                removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact/tags/{InstanceId}/{ContactId}"),
            path_params=[param[str]("ContactId", contact_id), param[str]("InstanceId", instance_id)],
            query_params=[param[list[str]]("TagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_contact_error_mapper,
            request_options=request_options,
        )

    def update_contact(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Adds or updates user-defined
        contact information associated with the specified contact. At least one field to be updated must be present in
        the request. You can add or update user-defined contact information for both ongoing and completed contacts.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. This is the identifier of the contact associated with the first
                interaction with your contact center.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contacts/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequest | ContactsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )

    def update_contact_attributes(
        self,
        *,
        body: ContactAttributesRequest | ContactAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactAttributesErrorBody]:
        """Creates or updates user-defined contact attributes associated with the specified contact. You can create or
        update user-defined attributes for both ongoing and completed contacts. For example, while the call is active,
        you can update the customer's name or the reason the customer called. You can add notes about steps that the
        agent took during the call that display to the next agent that takes the call. You can also update attributes
        for a contact using data from your CRM application and save the data with the contact in Connect Customer. You
        could also flag calls for additional analysis, such as legal review or to identify abusive callers. Contact
        attributes are available in Connect Customer for 24 months, and are then deleted. For information about contact
        record retention and the maximum size of the contact record attributes section, see Feature specifications in
        the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/attributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactAttributesRequest | ContactAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_attributes_error_mapper,
            request_options=request_options,
        )

    def update_contact_schedule(
        self,
        *,
        body: ContactScheduleRequest | ContactScheduleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactScheduleErrorBody]:
        """Updates the scheduled time of a task contact that is already scheduled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/schedule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactScheduleRequest | ContactScheduleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_schedule_error_mapper,
            request_options=request_options,
        )

    def update_contact_task_template(
        self,
        *,
        body: ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactTaskTemplateErrorBody]:
        """Updates the task template association on an existing task contact. You can update the task template on a
        contact before assignment to support tasks that are created without a template (for example Rules or disconnect
        flows) or change the agent interaction form to represent the latest task data (for example an initial request
        that was submitted as a refund gets updated to an account cancellation and requires a new template). This
        operation can only be used with task contacts that are in progress and not connected to an agent. A task
        template can be updated a maximum of 5 times per contact. The task's references must be compatible with the
        fields of the target task template. If the target template has a required field, the task must have a
        corresponding reference with a matching name and compatible type. The following task template field types map to
        reference types: TEXT, TEXT_AREA, BOOLEAN, and SINGLE_SELECT map to references of type STRING. NUMBER maps to
        references of type NUMBER. DATE_TIME maps to references of type DATE. URL maps to references of type URL. EMAIL
        maps to references of type EMAIL. References corresponding to TEXT fields must be fewer than 512 characters.
        TEXT_ARE

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/task-template"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_task_template_error_mapper,
            request_options=request_options,
        )

    def update_participant_authentication(
        self,
        *,
        body: (
            ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateParticipantAuthenticationErrorBody]:
        """Instructs Connect Customer to resume the authentication process. The subsequent actions depend on the request
        body contents: If a code is provided: Connect retrieves the identity information from Amazon Cognito and imports
        it into Connect Customer Profiles. If an error is provided: The error branch of the Authenticate Customer block
        is executed. The API returns a success response to acknowledge the request. However, the interaction and
        exchange of identity information occur asynchronously after the response is returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/update-participant-authentication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_participant_authentication_error_mapper,
            request_options=request_options,
        )

    def update_participant_role_config(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateParticipantRoleConfigErrorBody]:
        """Updates timeouts for when human chat participants are to be considered idle, and when agents are
        automatically disconnected from a chat due to idleness. You can set four timers: Customer idle timeout Customer
        auto-disconnect timeout Agent idle timeout Agent auto-disconnect timeout For more information about how chat
        timeouts work, see Set up chat timeouts for human participants.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/participant-role-config/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_participant_role_config_error_mapper,
            request_options=request_options,
        )


class AsyncContactsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_put_contact(
        self,
        instance_id: str,
        *,
        body: ContactBatchRequest | ContactBatchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutContactResponse, BatchPutContactErrorBody]:
        """Only the Connect Customer outbound campaigns service principal is allowed to assume a role in your account
        and call this API. Allows you to create a batch of contacts in Connect Customer. The outbound campaigns
        capability ingests dial requests via the PutDialRequestBatch API. It then uses BatchPutContact to create
        contacts corresponding to those dial requests. If agents are available, the dial requests are dialed out, which
        results in a voice call. The resulting voice call uses the same contactId that was created by BatchPutContact.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/batch/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactBatchRequest | ContactBatchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchPutContactResponse],
            error_mapper=batch_put_contact_error_mapper,
            request_options=request_options,
        )

    async def create_contact(
        self,
        *,
        body: ContactCreateContactRequest | ContactCreateContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContactResponse, CreateContactErrorBody]:
        """Only the VOICE, EMAIL, and TASK channels are supported. For VOICE: The supported initiation method is
        TRANSFER. The contacts created with this initiation method have a subtype connect:ExternalAudio. For EMAIL: The
        supported initiation methods are OUTBOUND, AGENT_REPLY, and FLOW. For TASK: The supported initiation method is
        API. Contacts created with this API have a sub-type of connect:ExternalTask. Creates a new VOICE, EMAIL, or TASK
        contact. After a contact is created, you can move it to the desired state by using the InitiateAs parameter.
        While you can use API to create task contacts that are in the COMPLETED state, you must contact Amazon Web
        Services Support before using it for bulk import use cases. Bulk import causes your requests to be throttled or
        fail if your CreateContact limits aren't high enough.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/create-contact"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactCreateContactRequest | ContactCreateContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContactResponse],
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    async def create_participant(
        self,
        *,
        body: ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateParticipantResponse, CreateParticipantErrorBody]:
        """Adds a new participant into an on-going chat contact or webRTC call. For more information, see Customize chat
        flow experiences by integrating custom participants or Enable multi-user web, in-app, and video calling.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/create-participant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactCreateParticipantRequest | ContactCreateParticipantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateParticipantResponse],
            error_mapper=create_participant_error_mapper,
            request_options=request_options,
        )

    async def create_persistent_contact_association(
        self,
        instance_id: str,
        initial_contact_id: str,
        *,
        body: ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePersistentContactAssociationResponse, CreatePersistentContactAssociationErrorBody]:
        """Enables rehydration of chats for the lifespan of a contact. For more information about chat rehydration, see
        Enable persistent chat in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            initial_contact_id: This is the contactId of the current contact that the CreatePersistentContactAssociation
                API is being called from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/contact/persistent-contact-association/{InstanceId}/{InitialContactId}"
            ),
            path_params=[param[str]("InstanceId", instance_id), param[str]("InitialContactId", initial_contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactPersistentContactAssociationRequest | ContactPersistentContactAssociationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePersistentContactAssociationResponse],
            error_mapper=create_persistent_contact_association_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_data(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactDeleteRequest | ContactDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactDataErrorBody]:
        """Deletes the specified fields containing personally identifiable information (PII) from a contact in the
        specified Connect Customer instance. We redact PII (such as customer endpoints, additional email recipients, and
        the email subject) from the contact and its associated contact trace record (CTR). The contact must be in a
        terminated state. This deletion is permanent and cannot be undone. Performing this operation permanently deletes
        the specified PII. There is no retention period; you cannot recover the data after deletion. We remove only the
        fields that Connect Customer identifies and stores as PII. Any PII that you place in fields outside the scope of
        this operation remains your responsibility to remove.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. You can delete PII only from a contact that has been disconnected
                (is in a terminated state).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/delete/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactDeleteRequest | ContactDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_data_error_mapper,
            request_options=request_options,
        )

    async def describe_contact(
        self, instance_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeContactResponse, DescribeContactErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Describes the specified
        contact. Use cases Following are common uses cases for this API: Retrieve contact information such as the
        caller's phone number and the specific number the caller dialed to integrate into custom monitoring or custom
        agent experience solutions. Detect when a customer chat session disconnects due to a network issue on the
        agent's end. Use the DisconnectReason field in the ContactTraceRecord to detect this event and then re-queue the
        chat for followup. Identify after contact work (ACW) duration and call recordings information when a COMPLETED
        event is received by using the contact event stream. Important things to know SystemEndpoint is not populated
        for contacts with initiation method of MONITOR, QUEUE_TRANSFER, or CALLBACK Contact information remains
        available in Connect Customer for 24 months from the InitiationTimestamp, and then it is deleted. Only contact
        information that is available in Connect Customer is returned by this API. Endpoints: See Connect Customer
        endpoints and quotas.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contacts/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeContactResponse],
            error_mapper=describe_contact_error_mapper,
            request_options=request_options,
        )

    async def dismiss_user_contact(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersContactRequest | UsersContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DismissUserContactErrorBody]:
        """Dismisses contacts from an agent’s CCP and returns the agent to an available state, which allows the agent to
        receive a new routed contact. Contacts can only be dismissed if they are in a MISSED, ERROR, ENDED, or REJECTED
        state in the Agent Event Stream.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/contact"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersContactRequest | UsersContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=dismiss_user_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contact_attributes(
        self, instance_id: str, initial_contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetContactAttributesResponse, GetContactAttributesErrorBody]:
        """Retrieves the contact attributes for the specified contact.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            initial_contact_id: The identifier of the initial contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/attributes/{InstanceId}/{InitialContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("InitialContactId", initial_contact_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetContactAttributesResponse],
            error_mapper=get_contact_attributes_error_mapper,
            request_options=request_options,
        )

    async def list_associated_contacts(
        self,
        instance_id: str,
        contact_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAssociatedContactsResponse, ListAssociatedContactsErrorBody]:
        """Provides information about contact tree, a list of associated contacts with a unique identifier.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/associated/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str]("contactId", contact_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAssociatedContactsResponse],
            error_mapper=list_associated_contacts_error_mapper,
            request_options=request_options,
        )

    async def list_contact_references(
        self,
        instance_id: str,
        contact_id: str,
        reference_types: list[ReferenceTypeOrStr],
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContactReferencesResponse, ListContactReferencesErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. For the specified
        referenceTypes, returns a list of references associated with the contact. References are links to documents that
        are related to a contact, such as emails, attachments, or URLs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the initial contact.
            reference_types: The type of reference.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. This is not expected to be set, because the value
                returned in the previous response is always null.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/contact/references/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            query_params=[
                param[list[ReferenceTypeOrStr]]("referenceTypes", reference_types),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContactReferencesResponse],
            error_mapper=list_contact_references_error_mapper,
            request_options=request_options,
        )

    async def list_realtime_contact_analysis_segments_v2(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRealtimeContactAnalysisSegmentsV2Response, ListRealtimeContactAnalysisSegmentsV2ErrorBody]:
        """Provides a list of analysis segments for a real-time chat analysis session. This API supports CHAT channels
        only. This API does not support VOICE. If you attempt to use it for VOICE, an InvalidRequestException occurs.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/list-real-time-analysis-segments-v2/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactListRealTimeAnalysisSegmentsV2Request | ContactListRealTimeAnalysisSegmentsV2RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRealtimeContactAnalysisSegmentsV2Response],
            error_mapper=list_realtime_contact_analysis_segments_v2_error_mapper,
            request_options=request_options,
        )

    async def monitor_contact(
        self,
        *,
        body: ContactMonitorRequest | ContactMonitorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MonitorContactResponse, MonitorContactErrorBody]:
        """Initiates silent monitoring of a contact. The Contact Control Panel (CCP) of the user specified by userId
        will be set to silent monitoring mode on the contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/monitor"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactMonitorRequest | ContactMonitorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MonitorContactResponse],
            error_mapper=monitor_contact_error_mapper,
            request_options=request_options,
        )

    async def pause_contact(
        self,
        *,
        body: ContactPauseRequest | ContactPauseRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PauseContactErrorBody]:
        """Pauses an ongoing task or email contact.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/pause"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactPauseRequest | ContactPauseRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=pause_contact_error_mapper,
            request_options=request_options,
        )

    async def resume_contact(
        self,
        *,
        body: ContactResumeRequest | ContactResumeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResumeContactErrorBody]:
        """Resumes a task or email contact in a paused state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/resume"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactResumeRequest | ContactResumeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=resume_contact_error_mapper,
            request_options=request_options,
        )

    async def resume_contact_recording(
        self,
        *,
        body: ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResumeContactRecordingErrorBody]:
        """When a contact is being recorded, and the recording has been suspended using SuspendContactRecording, this
        API resumes recording whatever recording is selected in the flow configuration: call, screen, or both. If only
        call recording or only screen recording is enabled, then it would resume. Voice and screen recordings are
        supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/resume-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactResumeRecordingRequest | ContactResumeRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=resume_contact_recording_error_mapper,
            request_options=request_options,
        )

    async def search_contacts(
        self,
        *,
        body: SearchContactsRequest | SearchContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchContactsResponse, SearchContactsErrorBody]:
        """Searches contacts in an Connect Customer instance.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/search-contacts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SearchContactsRequest | SearchContactsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchContactsResponse],
            error_mapper=search_contacts_error_mapper,
            request_options=request_options,
        )

    async def start_assistant_contact(
        self,
        *,
        body: ContactAssistantRequest | ContactAssistantRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAssistantContactResponse, StartAssistantContactErrorBody]:
        """Starts a chat contact with an AI agent. Use the returned ParticipantToken with the
        CreateParticipantConnection operation. For more information about chat, see the following topics in the Connect
        Customer Administrator Guide: Concepts: Web and mobile messaging capabilities in Connect Customer Connect
        Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/assistant"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactAssistantRequest | ContactAssistantRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAssistantContactResponse],
            error_mapper=start_assistant_contact_error_mapper,
            request_options=request_options,
        )

    async def start_chat_contact(
        self,
        *,
        body: ContactChatRequest | ContactChatRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartChatContactResponse, StartChatContactErrorBody]:
        """Initiates a flow to start a new chat for the customer. Response of this API provides a token required to
        obtain credentials from the CreateParticipantConnection API in the Connect Customer Participant Service. When a
        new chat contact is successfully created, clients must subscribe to the participant’s connection for the created
        chat within 5 minutes. This is achieved by invoking CreateParticipantConnection with WEBSOCKET and
        CONNECTION_CREDENTIALS. To receive connection information directly in the response, set ConnectionTypes on the
        request. To initiate real-time message streaming when the chat is created, set ChatStreamingConfiguration on the
        request. Both parameters are optional. A 429 error occurs in the following situations: API rate limit is
        exceeded. API TPS throttling returns a TooManyRequests exception. The quota for concurrent active chats is
        exceeded. Active chat throttling returns a LimitExceededException. If you use the ChatDurationInMinutes
        parameter and receive a 400 error, your account may not support the ability to configure custom chat durations.
        For more information, contact Amazon Web Services Support. For more information about chat, see the following
        topics in

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/chat"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactChatRequest | ContactChatRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartChatContactResponse],
            error_mapper=start_chat_contact_error_mapper,
            request_options=request_options,
        )

    async def start_contact_conversational_analytics_job(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: (
            ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartContactConversationalAnalyticsJobResponse, StartContactConversationalAnalyticsJobErrorBody]:
        """Starts a Contact Lens post-call analytics job for the specified contact. This API runs Conversational
        Analytics post-contact analysis on a voice recording that is already attached to the contact, generating
        transcription, sentiment analysis, redaction, and summarization results based on the provided configuration. A
        voice recording must already be attached to the contact before calling this API. Use CreateAttachedFile to
        attach a recording from an S3 source URI. For example, you can call CreateContact, then CreateAttachedFile, then
        StartContactConversationalAnalyticsJob to create a contact, attach a recording, and run post-call analytics.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-conversational-analytics-job/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactStartConversationalAnalyticsJobRequest | ContactStartConversationalAnalyticsJobRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartContactConversationalAnalyticsJobResponse],
            error_mapper=start_contact_conversational_analytics_job_error_mapper,
            request_options=request_options,
        )

    async def start_contact_media_processing(
        self,
        *,
        body: ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartContactMediaProcessingErrorBody]:
        """Enables in-flight message processing for an ongoing chat session. Message processing will stay active for the
        rest of the chat, even if an individual contact segment ends.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-contact-media-processing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactStartContactMediaProcessingRequest | ContactStartContactMediaProcessingRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_contact_media_processing_error_mapper,
            request_options=request_options,
        )

    async def start_contact_recording(
        self,
        *,
        body: ContactStartRecordingRequest | ContactStartRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartContactRecordingErrorBody]:
        """Starts recording the contact: If the API is called before the agent joins the call, recording starts when the
        agent joins the call. If the API is called after the agent joins the call, recording starts at the time of the
        API call. StartContactRecording is a one-time action. For example, if you use StopContactRecording to stop
        recording an ongoing call, you can't use StartContactRecording to restart it. For scenarios where the recording
        has started and you want to suspend and resume it, such as when collecting sensitive information (for example, a
        credit card number), use SuspendContactRecording and ResumeContactRecording. You can use this API to override
        the recording behavior configured in the Set recording behavior block. Only voice recordings are supported at
        this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStartRecordingRequest | ContactStartRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_contact_recording_error_mapper,
            request_options=request_options,
        )

    async def start_contact_streaming(
        self,
        *,
        body: ContactStartStreamingRequest | ContactStartStreamingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartContactStreamingResponse, StartContactStreamingErrorBody]:
        """Initiates real-time message streaming for a new chat contact. For more information about message streaming,
        see Enable real-time chat message streaming in the Connect Customer Administrator Guide. For more information
        about chat, see the following topics in the Connect Customer Administrator Guide: Concepts: Web and mobile
        messaging capabilities in Connect Customer Connect Customer Chat security best practices

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/start-streaming"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStartStreamingRequest | ContactStartStreamingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartContactStreamingResponse],
            error_mapper=start_contact_streaming_error_mapper,
            request_options=request_options,
        )

    async def start_email_contact(
        self,
        *,
        body: ContactEmailRequest | ContactEmailRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartEmailContactResponse, StartEmailContactErrorBody]:
        """Creates an inbound email contact and initiates a flow to start the email contact for the customer. Response
        of this API provides the ContactId of the email contact created.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/email"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactEmailRequest | ContactEmailRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartEmailContactResponse],
            error_mapper=start_email_contact_error_mapper,
            request_options=request_options,
        )

    async def start_outbound_chat_contact(
        self,
        *,
        body: ContactOutboundChatRequest | ContactOutboundChatRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOutboundChatContactResponse, StartOutboundChatContactErrorBody]:
        """Initiates a new outbound SMS or WhatsApp contact to a customer. Response of this API provides the ContactId
        of the outbound SMS or WhatsApp contact created. SourceEndpoint only supports Endpoints with
        CONNECT_PHONENUMBER_ARN as Type and DestinationEndpoint only supports Endpoints with TELEPHONE_NUMBER as Type.
        ContactFlowId initiates the flow to manage the new contact created. This API can be used to initiate outbound
        SMS or WhatsApp contacts for an agent, or it can also deflect an ongoing contact to an outbound SMS or WhatsApp
        contact by using the StartOutboundChatContact Flow Action. For more information about using SMS or WhatsApp in
        Connect Customer, see the following topics in the Connect Customer Administrator Guide: Set up SMS messaging
        Request an SMS-enabled phone number through Amazon Web Services End User Messaging SMS Set up WhatsApp Business
        messaging

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/outbound-chat"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactOutboundChatRequest | ContactOutboundChatRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartOutboundChatContactResponse],
            error_mapper=start_outbound_chat_contact_error_mapper,
            request_options=request_options,
        )

    async def start_outbound_email_contact(
        self,
        *,
        body: ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOutboundEmailContactResponse, StartOutboundEmailContactErrorBody]:
        """Initiates a flow to send an agent reply or outbound email contact (created from the CreateContact API) to a
        customer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/outbound-email"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactOutboundEmailRequest | ContactOutboundEmailRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartOutboundEmailContactResponse],
            error_mapper=start_outbound_email_contact_error_mapper,
            request_options=request_options,
        )

    async def start_outbound_voice_contact(
        self,
        *,
        body: ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOutboundVoiceContactResponse, StartOutboundVoiceContactErrorBody]:
        """Places an outbound call to a contact, and then initiates the flow. It performs the actions in the flow that's
        specified (in ContactFlowId). Agents do not initiate the outbound API, which means that they do not dial the
        contact. If the flow places an outbound call to a contact, and then puts the contact in queue, the call is then
        routed to the agent, like any other inbound case. Dialing timeout for this operation can be configured with the
        “RingTimeoutInSeconds” parameter. If not specified, the default dialing timeout will be 60 seconds which means
        if the call is not connected within 60 seconds, it fails. UK numbers with a 447 prefix are not allowed by
        default. Before you can dial these UK mobile numbers, you must submit a service quota increase request. For more
        information, see Connect Customer Service Quotas in the Connect Customer Administrator Guide. Campaign calls are
        not allowed by default. Before you can make a call with TrafficType = CAMPAIGN, you must submit a service quota
        increase request to the quota Connect Customer campaigns. For Preview dialing mode, only the Amazon Connect
        outbound campaigns service principal is allowed to assume a role in your account and call this

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/outbound-voice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactOutboundVoiceRequest | ContactOutboundVoiceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartOutboundVoiceContactResponse],
            error_mapper=start_outbound_voice_contact_error_mapper,
            request_options=request_options,
        )

    async def start_screen_sharing(
        self,
        *,
        body: ContactScreenSharingRequest | ContactScreenSharingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartScreenSharingErrorBody]:
        """Starts screen sharing for a contact. For more information about screen sharing, see Set up in-app, web, video
        calling, and screen sharing capabilities in the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/screen-sharing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactScreenSharingRequest | ContactScreenSharingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_screen_sharing_error_mapper,
            request_options=request_options,
        )

    async def start_task_contact(
        self,
        *,
        body: ContactTaskRequest | ContactTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartTaskContactResponse, StartTaskContactErrorBody]:
        """Initiates a flow to start a new task contact. For more information about task contacts, see Concepts: Tasks
        in Connect Customer in the Connect Customer Administrator Guide. When using PreviousContactId and
        RelatedContactId input parameters, note the following: PreviousContactId Any updates to user-defined task
        contact attributes on any contact linked through the same PreviousContactId will affect every contact in the
        chain. There can be a maximum of 12 linked task contacts in a chain. That is, 12 task contacts can be created
        that share the same PreviousContactId. RelatedContactId Copies contact attributes from the related task contact
        to the new contact. Any update on attributes in a new task contact does not update attributes on previous
        contact. There’s no limit on the number of task contacts that can be created that use the same RelatedContactId.
        In addition, when calling StartTaskContact include only one of these parameters: ContactFlowID, QuickConnectID,
        or TaskTemplateID. Only one parameter is required as long as the task template has a flow configured to run it.
        If more than one parameter is specified, or only the TaskTemplateID is specified but it does not have a flow
        confi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTaskRequest | ContactTaskRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartTaskContactResponse],
            error_mapper=start_task_contact_error_mapper,
            request_options=request_options,
        )

    async def start_web_rtc_contact(
        self,
        *,
        body: ContactWebrtcRequest | ContactWebrtcRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartWebRtcContactResponse, StartWebRtcContactErrorBody]:
        """Places an inbound in-app, web, or video call to a contact, and then initiates the flow. It performs the
        actions in the flow that are specified (in ContactFlowId) and present in the Connect Customer instance
        (specified as InstanceId).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/webrtc"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactWebrtcRequest | ContactWebrtcRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartWebRtcContactResponse],
            error_mapper=start_web_rtc_contact_error_mapper,
            request_options=request_options,
        )

    async def stop_contact(
        self,
        *,
        body: ContactStopRequest | ContactStopRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactErrorBody]:
        """Ends the specified contact. Use this API to stop queued callbacks. It does not work for voice contacts that
        use the following initiation methods: DISCONNECT TRANSFER QUEUE_TRANSFER EXTERNAL_OUTBOUND MONITOR Chat and task
        contacts can be terminated in any state, regardless of initiation method.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStopRequest | ContactStopRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_contact_error_mapper,
            request_options=request_options,
        )

    async def stop_contact_media_processing(
        self,
        *,
        body: ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactMediaProcessingErrorBody]:
        """Stops in-flight message processing for an ongoing chat session.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop-contact-media-processing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactStopContactMediaProcessingRequest | ContactStopContactMediaProcessingRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_contact_media_processing_error_mapper,
            request_options=request_options,
        )

    async def stop_contact_recording(
        self,
        *,
        body: ContactStopRecordingRequest | ContactStopRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactRecordingErrorBody]:
        """Stops recording a call when a contact is being recorded. StopContactRecording is a one-time action. If you
        use StopContactRecording to stop recording an ongoing call, you can't use StartContactRecording to restart it.
        For scenarios where the recording has started and you want to suspend it for sensitive information (for example,
        to collect a credit card number), and then restart it, use SuspendContactRecording and ResumeContactRecording.
        Only voice recordings are supported at this time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStopRecordingRequest | ContactStopRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_contact_recording_error_mapper,
            request_options=request_options,
        )

    async def stop_contact_streaming(
        self,
        *,
        body: ContactStopStreamingRequest | ContactStopStreamingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StopContactStreamingErrorBody]:
        """Ends message streaming on a specified contact. To restart message streaming on that contact, call the
        StartContactStreaming API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/stop-streaming"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactStopStreamingRequest | ContactStopStreamingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_contact_streaming_error_mapper,
            request_options=request_options,
        )

    async def suspend_contact_recording(
        self,
        *,
        body: ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SuspendContactRecordingErrorBody]:
        """When a contact is being recorded, this API suspends recording whatever is selected in the flow configuration:
        call (IVR or agent), screen, or both. If only call recording or only screen recording is enabled, then it would
        be suspended. For example, you might suspend the screen recording while collecting sensitive information, such
        as a credit card number. Then use ResumeContactRecording to restart recording the screen. The period of time
        that the recording is suspended is filled with silence in the final recording. Voice (IVR, agent) and screen
        recordings are supported.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/suspend-recording"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactSuspendRecordingRequest | ContactSuspendRecordingRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=suspend_contact_recording_error_mapper,
            request_options=request_options,
        )

    async def tag_contact(
        self,
        *,
        body: ContactTagsRequest | ContactTagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagContactErrorBody]:
        """Adds the specified tags to the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTagsRequest | ContactTagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_contact_error_mapper,
            request_options=request_options,
        )

    async def transfer_contact(
        self,
        *,
        body: ContactTransferRequest | ContactTransferRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TransferContactResponse, TransferContactErrorBody]:
        """Transfers TASK or EMAIL contacts from one agent or queue to another agent or queue at any point after a
        contact is created. You can transfer a contact to another queue by providing the flow which orchestrates the
        contact to the destination queue. This gives you more control over contact handling and helps you adhere to the
        service level agreement (SLA) guaranteed to your customers. Note the following requirements: Transfer is only
        supported for TASK and EMAIL contacts. Do not use both QueueId and UserId in the same call. The following flow
        types are supported: Inbound flow, Transfer to agent flow, and Transfer to queue flow. The TransferContact API
        can be called only on active contacts. A contact cannot be transferred more than 11 times.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/transfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTransferRequest | ContactTransferRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TransferContactResponse],
            error_mapper=transfer_contact_error_mapper,
            request_options=request_options,
        )

    async def untag_contact(
        self,
        contact_id: str,
        instance_id: str,
        tag_keys: list[str],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagContactErrorBody]:
        """Removes the specified tags from the contact resource. For more information about this API is used, see Set up
        granular billing for a detailed view of your Connect Customer usage.

        Args:
            contact_id: The identifier of the contact in this instance of Connect Customer.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            tag_keys: A list of tag keys. Existing tags on the contact whose keys are members of this list will be
                removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/contact/tags/{InstanceId}/{ContactId}"),
            path_params=[param[str]("ContactId", contact_id), param[str]("InstanceId", instance_id)],
            query_params=[param[list[str]]("TagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_contact_error_mapper,
            request_options=request_options,
        )

    async def update_contact(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactsRequest | ContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactErrorBody]:
        """This API is in preview release for Connect Customer and is subject to change. Adds or updates user-defined
        contact information associated with the specified contact. At least one field to be updated must be present in
        the request. You can add or update user-defined contact information for both ongoing and completed contacts.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact. This is the identifier of the contact associated with the first
                interaction with your contact center.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contacts/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactsRequest | ContactsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )

    async def update_contact_attributes(
        self,
        *,
        body: ContactAttributesRequest | ContactAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactAttributesErrorBody]:
        """Creates or updates user-defined contact attributes associated with the specified contact. You can create or
        update user-defined attributes for both ongoing and completed contacts. For example, while the call is active,
        you can update the customer's name or the reason the customer called. You can add notes about steps that the
        agent took during the call that display to the next agent that takes the call. You can also update attributes
        for a contact using data from your CRM application and save the data with the contact in Connect Customer. You
        could also flag calls for additional analysis, such as legal review or to identify abusive callers. Contact
        attributes are available in Connect Customer for 24 months, and are then deleted. For information about contact
        record retention and the maximum size of the contact record attributes section, see Feature specifications in
        the Connect Customer Administrator Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/attributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactAttributesRequest | ContactAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_attributes_error_mapper,
            request_options=request_options,
        )

    async def update_contact_schedule(
        self,
        *,
        body: ContactScheduleRequest | ContactScheduleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactScheduleErrorBody]:
        """Updates the scheduled time of a task contact that is already scheduled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/schedule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactScheduleRequest | ContactScheduleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_schedule_error_mapper,
            request_options=request_options,
        )

    async def update_contact_task_template(
        self,
        *,
        body: ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactTaskTemplateErrorBody]:
        """Updates the task template association on an existing task contact. You can update the task template on a
        contact before assignment to support tasks that are created without a template (for example Rules or disconnect
        flows) or change the agent interaction form to represent the latest task data (for example an initial request
        that was submitted as a refund gets updated to an account cancellation and requires a new template). This
        operation can only be used with task contacts that are in progress and not connected to an agent. A task
        template can be updated a maximum of 5 times per contact. The task's references must be compatible with the
        fields of the target task template. If the target template has a required field, the task must have a
        corresponding reference with a matching name and compatible type. The following task template field types map to
        reference types: TEXT, TEXT_AREA, BOOLEAN, and SINGLE_SELECT map to references of type STRING. NUMBER maps to
        references of type NUMBER. DATE_TIME maps to references of type DATE. URL maps to references of type URL. EMAIL
        maps to references of type EMAIL. References corresponding to TEXT fields must be fewer than 512 characters.
        TEXT_ARE

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/task-template"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactTaskTemplateRequest | ContactTaskTemplateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_task_template_error_mapper,
            request_options=request_options,
        )

    async def update_participant_authentication(
        self,
        *,
        body: (
            ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateParticipantAuthenticationErrorBody]:
        """Instructs Connect Customer to resume the authentication process. The subsequent actions depend on the request
        body contents: If a code is provided: Connect retrieves the identity information from Amazon Cognito and imports
        it into Connect Customer Profiles. If an error is provided: The error branch of the Authenticate Customer block
        is executed. The API returns a success response to acknowledge the request. However, the interaction and
        exchange of identity information occur asynchronously after the response is returned.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact/update-participant-authentication"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ContactUpdateParticipantAuthenticationRequest | ContactUpdateParticipantAuthenticationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_participant_authentication_error_mapper,
            request_options=request_options,
        )

    async def update_participant_role_config(
        self,
        instance_id: str,
        contact_id: str,
        *,
        body: ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateParticipantRoleConfigErrorBody]:
        """Updates timeouts for when human chat participants are to be considered idle, and when agents are
        automatically disconnected from a chat due to idleness. You can set four timers: Customer idle timeout Customer
        auto-disconnect timeout Agent idle timeout Agent auto-disconnect timeout For more information about how chat
        timeouts work, see Set up chat timeouts for human participants.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_id: The identifier of the contact in this instance of Connect Customer.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/contact/participant-role-config/{InstanceId}/{ContactId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactParticipantRoleConfigRequest | ContactParticipantRoleConfigRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_participant_role_config_error_mapper,
            request_options=request_options,
        )
