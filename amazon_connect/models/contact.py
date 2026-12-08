from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .additional_email_recipients import AdditionalEmailRecipients, AdditionalEmailRecipientsDict
from .agent_info import AgentInfo, AgentInfoDict
from .campaign import Campaign, CampaignDict
from .case_entry import CaseEntry, CaseEntryDict
from .chat_metrics import ChatMetrics, ChatMetricsDict
from .contact_details import ContactDetails, ContactDetailsDict
from .contact_evaluation import ContactEvaluation, ContactEvaluationDict
from .contact_lens import ContactLens, ContactLensDict
from .customer import Customer, CustomerDict
from .customer_voice_activity import CustomerVoiceActivity, CustomerVoiceActivityDict
from .disconnect_details import DisconnectDetails, DisconnectDetailsDict
from .endpoint_info import EndpointInfo, EndpointInfoDict
from .enums.answering_machine_detection_status import AnsweringMachineDetectionStatusOrStr
from .enums.channel_amazon_connect_service_contacts_api import ChannelAmazonConnectServiceContactsApiOrStr
from .enums.initiation_method import InitiationMethodOrStr
from .global_resiliency_metadata import GlobalResiliencyMetadata, GlobalResiliencyMetadataDict
from .next_contact_entry import NextContactEntry, NextContactEntryDict
from .outbound_strategy import OutboundStrategy, OutboundStrategyDict
from .quality_metrics import QualityMetrics, QualityMetricsDict
from .queue_info import QueueInfo, QueueInfoDict
from .recording_info import RecordingInfo, RecordingInfoDict
from .routing_criteria import RoutingCriteria, RoutingCriteriaDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict
from .task_template_info_v2 import TaskTemplateInfoV2, TaskTemplateInfoV2Dict
from .wisdom_info import WisdomInfo, WisdomInfoDict


class Contact(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the contact."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier for the contact."""

    initial_contact_id: Optional[str] = Field(default=UNSET, alias="InitialContactId")
    """If this contact is related to other contacts, this is the ID of the initial contact."""

    previous_contact_id: Optional[str] = Field(default=UNSET, alias="PreviousContactId")
    """If this contact is not the first contact, this is the ID of the previous contact."""

    contact_association_id: Optional[str] = Field(default=UNSET, alias="ContactAssociationId")
    """This is the root contactId which is used as a unique identifier for all subsequent contacts in a contact tree."""

    initiation_method: Optional[InitiationMethodOrStr] = Field(default=UNSET, alias="InitiationMethod")
    """Indicates how the contact was initiated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the contact."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the contact."""

    channel: Optional[ChannelAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="Channel")
    """How the contact reached your contact center."""

    queue_info: Optional[QueueInfo] = Field(default=UNSET, alias="QueueInfo")
    agent_info: Optional[AgentInfo] = Field(default=UNSET, alias="AgentInfo")
    initiation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InitiationTimestamp")
    """The date and time this contact was initiated, in UTC time. For INBOUND, this is when the contact arrived. For
    OUTBOUND, this is when the agent began dialing. For CALLBACK, this is when the callback contact was created. For
    TRANSFER and QUEUE_TRANSFER, this is when the transfer was initiated. For API, this is when the request arrived. For
    EXTERNAL_OUTBOUND, this is when the agent started dialing the external participant. For MONITOR, this is when the
    supervisor started listening to a contact."""

    disconnect_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DisconnectTimestamp")
    """The date and time that the customer endpoint disconnected from the current contact, in UTC time. In transfer
    scenarios, the DisconnectTimestamp of the previous contact indicates the date and time when that contact ended."""

    last_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTimestamp")
    """The timestamp when contact was last updated."""

    last_paused_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastPausedTimestamp")
    """The timestamp when the contact was last paused."""

    last_resumed_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastResumedTimestamp")
    """The timestamp when the contact was last resumed."""

    ring_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RingStartTimestamp")
    """The timestamp when ringing started for a campaign call."""

    total_pause_count: Optional[int] = Field(default=UNSET, alias="TotalPauseCount")
    """Total pause count for a contact."""

    total_pause_duration_in_seconds: Optional[int] = Field(default=UNSET, alias="TotalPauseDurationInSeconds")
    """Total pause duration for a contact in seconds."""

    scheduled_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScheduledTimestamp")
    """The timestamp, in Unix epoch time format, at which to start running the inbound flow."""

    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The contactId that is related to this contact."""

    wisdom_info: Optional[WisdomInfo] = Field(default=UNSET, alias="WisdomInfo")
    customer_id: Optional[str] = Field(default=UNSET, alias="CustomerId")
    """The customer's identification number. For example, the CustomerId may be a customer number from your CRM. You can
    create a Lambda function to pull the unique customer ID of the caller from your CRM system. If you enable Connect
    Customer Voice ID capability, this attribute is populated with the CustomerSpeakerId of the caller."""

    customer_endpoint: Optional[EndpointInfo] = Field(default=UNSET, alias="CustomerEndpoint")
    system_endpoint: Optional[EndpointInfo] = Field(default=UNSET, alias="SystemEndpoint")
    queue_time_adjustment_seconds: Optional[int] = Field(default=UNSET, alias="QueueTimeAdjustmentSeconds")
    """An integer that represents the queue time adjust to be applied to the contact, in seconds (longer / larger queue
    time are routed preferentially). Cannot be specified if the QueuePriority is specified. Must be statically defined
    and a valid integer value."""

    queue_priority: Optional[int] = Field(default=UNSET, alias="QueuePriority")
    """An integer that represents the queue priority to be applied to the contact (lower priorities are routed
    preferentially). Cannot be specified if the QueueTimeAdjustmentSeconds is specified. Must be statically defined,
    must be larger than zero, and a valid integer value. Default Value is 5."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with the contact. This contains both Amazon Web Services generated and user-defined tags."""

    connected_to_system_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConnectedToSystemTimestamp")
    """The timestamp when customer endpoint connected to Connect Customer."""

    routing_criteria: Optional[RoutingCriteria] = Field(default=UNSET, alias="RoutingCriteria")
    customer: Optional[Customer] = Field(default=UNSET, alias="Customer")
    campaign: Optional[Campaign] = Field(default=UNSET, alias="Campaign")
    answering_machine_detection_status: Optional[AnsweringMachineDetectionStatusOrStr] = Field(
        default=UNSET, alias="AnsweringMachineDetectionStatus"
    )
    """Indicates how an outbound campaign call is actually disposed if the contact is connected to Connect Customer."""

    customer_voice_activity: Optional[CustomerVoiceActivity] = Field(default=UNSET, alias="CustomerVoiceActivity")
    quality_metrics: Optional[QualityMetrics] = Field(default=UNSET, alias="QualityMetrics")
    chat_metrics: Optional[ChatMetrics] = Field(default=UNSET, alias="ChatMetrics")
    disconnect_details: Optional[DisconnectDetails] = Field(default=UNSET, alias="DisconnectDetails")
    additional_email_recipients: Optional[AdditionalEmailRecipients] = Field(
        default=UNSET, alias="AdditionalEmailRecipients"
    )
    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments using an attribute map. The
    attributes are standard Connect Customer attributes and can be accessed in flows. Attribute keys can include only
    alphanumeric, -, and _ characters. This field can be used to show channel subtype. For example, connect:Guide or
    connect:SMS."""

    recordings: Optional[list[RecordingInfo]] = Field(default=UNSET, alias="Recordings")
    """If recording was enabled, this is information about the recordings."""

    disconnect_reason: Optional[str] = Field(default=UNSET, alias="DisconnectReason")
    """The disconnect reason for the contact. For a list and description of all the possible disconnect reasons by
    channel, see DisconnectReason under ContactTraceRecord in the Connect Customer Administrator Guide."""

    contact_evaluations: Optional[dict[str, ContactEvaluation]] = Field(default=UNSET, alias="ContactEvaluations")
    """Information about the contact evaluations where the key is the FormId, which is a unique identifier for the
    form."""

    task_template_info: Optional[TaskTemplateInfoV2] = Field(default=UNSET, alias="TaskTemplateInfo")
    cases: Optional[list[CaseEntry]] = Field(default=UNSET, alias="Cases")
    """A list of cases associated with the contact. This field is populated when one or more cases have been linked to
    the contact."""

    contact_details: Optional[ContactDetails] = Field(default=UNSET, alias="ContactDetails")
    outbound_strategy: Optional[OutboundStrategy] = Field(default=UNSET, alias="OutboundStrategy")
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """The attributes of the contact."""

    next_contacts: Optional[list[NextContactEntry]] = Field(default=UNSET, alias="NextContacts")
    """List of next contact entries for the contact."""

    global_resiliency_metadata: Optional[GlobalResiliencyMetadata] = Field(
        default=UNSET, alias="GlobalResiliencyMetadata"
    )
    contact_lens: Optional[ContactLens] = Field(default=UNSET, alias="ContactLens")


class ContactDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    initial_contact_id: NotRequired[str]
    previous_contact_id: NotRequired[str]
    contact_association_id: NotRequired[str]
    initiation_method: NotRequired[InitiationMethodOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    channel: NotRequired[ChannelAmazonConnectServiceContactsApiOrStr]
    queue_info: NotRequired[QueueInfoDict]
    agent_info: NotRequired[AgentInfoDict]
    initiation_timestamp: NotRequired[RFC3339DateTime]
    disconnect_timestamp: NotRequired[RFC3339DateTime]
    last_update_timestamp: NotRequired[RFC3339DateTime]
    last_paused_timestamp: NotRequired[RFC3339DateTime]
    last_resumed_timestamp: NotRequired[RFC3339DateTime]
    ring_start_timestamp: NotRequired[RFC3339DateTime]
    total_pause_count: NotRequired[int]
    total_pause_duration_in_seconds: NotRequired[int]
    scheduled_timestamp: NotRequired[RFC3339DateTime]
    related_contact_id: NotRequired[str]
    wisdom_info: NotRequired[WisdomInfoDict]
    customer_id: NotRequired[str]
    customer_endpoint: NotRequired[EndpointInfoDict]
    system_endpoint: NotRequired[EndpointInfoDict]
    queue_time_adjustment_seconds: NotRequired[int]
    queue_priority: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    connected_to_system_timestamp: NotRequired[RFC3339DateTime]
    routing_criteria: NotRequired[RoutingCriteriaDict]
    customer: NotRequired[CustomerDict]
    campaign: NotRequired[CampaignDict]
    answering_machine_detection_status: NotRequired[AnsweringMachineDetectionStatusOrStr]
    customer_voice_activity: NotRequired[CustomerVoiceActivityDict]
    quality_metrics: NotRequired[QualityMetricsDict]
    chat_metrics: NotRequired[ChatMetricsDict]
    disconnect_details: NotRequired[DisconnectDetailsDict]
    additional_email_recipients: NotRequired[AdditionalEmailRecipientsDict]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
    recordings: NotRequired[list[RecordingInfoDict]]
    disconnect_reason: NotRequired[str]
    contact_evaluations: NotRequired[dict[str, ContactEvaluationDict]]
    task_template_info: NotRequired[TaskTemplateInfoV2Dict]
    cases: NotRequired[list[CaseEntryDict]]
    contact_details: NotRequired[ContactDetailsDict]
    outbound_strategy: NotRequired[OutboundStrategyDict]
    attributes: NotRequired[dict[str, str]]
    next_contacts: NotRequired[list[NextContactEntryDict]]
    global_resiliency_metadata: NotRequired[GlobalResiliencyMetadataDict]
    contact_lens: NotRequired[ContactLensDict]
