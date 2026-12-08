from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .contact_search_summary_agent_info import ContactSearchSummaryAgentInfo, ContactSearchSummaryAgentInfoDict
from .contact_search_summary_ai_agent_info import ContactSearchSummaryAiAgentInfo, ContactSearchSummaryAiAgentInfoDict
from .contact_search_summary_queue_info import ContactSearchSummaryQueueInfo, ContactSearchSummaryQueueInfoDict
from .contact_search_summary_segment_attribute_value import (
    ContactSearchSummarySegmentAttributeValue,
    ContactSearchSummarySegmentAttributeValueDict,
)
from .enums.channel_amazon_connect_service_contacts_api import ChannelAmazonConnectServiceContactsApiOrStr
from .enums.initiation_method import InitiationMethodOrStr
from .global_resiliency_metadata import GlobalResiliencyMetadata, GlobalResiliencyMetadataDict
from .routing_criteria import RoutingCriteria, RoutingCriteriaDict


class ContactSearchSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the contact."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the contact summary."""

    initial_contact_id: Optional[str] = Field(default=UNSET, alias="InitialContactId")
    """If this contact is related to other contacts, this is the ID of the initial contact."""

    previous_contact_id: Optional[str] = Field(default=UNSET, alias="PreviousContactId")
    """If this contact is not the first contact, this is the ID of the previous contact."""

    initiation_method: Optional[InitiationMethodOrStr] = Field(default=UNSET, alias="InitiationMethod")
    """Indicates how the contact was initiated."""

    channel: Optional[ChannelAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="Channel")
    """How the contact reached your contact center."""

    queue_info: Optional[ContactSearchSummaryQueueInfo] = Field(default=UNSET, alias="QueueInfo")
    agent_info: Optional[ContactSearchSummaryAgentInfo] = Field(default=UNSET, alias="AgentInfo")
    initiation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InitiationTimestamp")
    """The date and time this contact was initiated, in UTC time. For INBOUND, this is when the contact arrived. For
    OUTBOUND, this is when the agent began dialing. For CALLBACK, this is when the callback contact was created. For
    TRANSFER and QUEUE_TRANSFER, this is when the transfer was initiated. For API, this is when the request arrived. For
    EXTERNAL_OUTBOUND, this is when the agent started dialing the external participant. For MONITOR, this is when the
    supervisor started listening to a contact."""

    disconnect_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DisconnectTimestamp")
    """The timestamp when the customer endpoint disconnected from Connect Customer."""

    scheduled_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ScheduledTimestamp")
    """The timestamp, in Unix epoch time format, at which to start running the inbound flow."""

    segment_attributes: Optional[dict[str, ContactSearchSummarySegmentAttributeValue]] = Field(
        default=UNSET, alias="SegmentAttributes"
    )
    """Set of segment attributes for a contact."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Indicates name of the contact."""

    routing_criteria: Optional[RoutingCriteria] = Field(default=UNSET, alias="RoutingCriteria")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tags associated with the contact. This contains both Amazon Web Services generated and user-defined tags."""

    global_resiliency_metadata: Optional[GlobalResiliencyMetadata] = Field(
        default=UNSET, alias="GlobalResiliencyMetadata"
    )
    ai_agent_info: Optional[list[ContactSearchSummaryAiAgentInfo]] = Field(default=UNSET, alias="AiAgentInfo")
    """Information about the AI agents involved in the contact."""


class ContactSearchSummaryDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    initial_contact_id: NotRequired[str]
    previous_contact_id: NotRequired[str]
    initiation_method: NotRequired[InitiationMethodOrStr]
    channel: NotRequired[ChannelAmazonConnectServiceContactsApiOrStr]
    queue_info: NotRequired[ContactSearchSummaryQueueInfoDict]
    agent_info: NotRequired[ContactSearchSummaryAgentInfoDict]
    initiation_timestamp: NotRequired[RFC3339DateTime]
    disconnect_timestamp: NotRequired[RFC3339DateTime]
    scheduled_timestamp: NotRequired[RFC3339DateTime]
    segment_attributes: NotRequired[dict[str, ContactSearchSummarySegmentAttributeValueDict]]
    name: NotRequired[str]
    routing_criteria: NotRequired[RoutingCriteriaDict]
    tags: NotRequired[dict[str, str]]
    global_resiliency_metadata: NotRequired[GlobalResiliencyMetadataDict]
    ai_agent_info: NotRequired[list[ContactSearchSummaryAiAgentInfoDict]]
