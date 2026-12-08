from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .answer_machine_detection_config import AnswerMachineDetectionConfig, AnswerMachineDetectionConfigDict
from .enums.traffic_type import TrafficTypeOrStr
from .outbound_strategy import OutboundStrategy, OutboundStrategyDict
from .reference import Reference, ReferenceDict


class ContactOutboundVoiceRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a voice contact that is shown to an agent in the Contact Control Panel (CCP)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the voice contact that appears in the agent's snapshot in the CCP logs. For more information
    about CCP logs, see Download and review CCP logs in the Connect Customer Administrator Guide."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """A formatted URL that is shown to an agent in the Contact Control Panel (CCP). Contacts can have the following
    reference types at the time of creation: URL | NUMBER | STRING | DATE | EMAIL. ATTACHMENT is not a supported
    reference type during voice contact creation."""

    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The contactId that is related to this contact. Linking voice, task, or chat by using RelatedContactID copies over
    contact attributes from the related contact to the new contact. All updates to user-defined attributes in the new
    contact are limited to the individual contact ID. There are no limits to the number of contacts that can be linked
    by using RelatedContactId."""

    destination_phone_number: str = Field(alias="DestinationPhoneNumber")
    """The phone number of the customer, in E.164 format."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow for the outbound call. To see the ContactFlowId in the Connect Customer admin website,
    on the navigation menu go to Routing, Contact Flows. Choose the flow. On the flow page, under the name of the flow,
    choose Show additional flow information. The ContactFlowId is the last part of the ARN, shown here in bold:
    arn:aws:connect:us-west-2:xxxxxxxxxxxx:instance/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx/contact-flow/846ec553-a005-41c0-8341-xxxxxxxxxxxx"""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. The token is valid for 7 days after creation. If a contact is already started, the contact ID
    is returned."""

    source_phone_number: Optional[str] = Field(default=UNSET, alias="SourcePhoneNumber")
    """The phone number associated with the Connect Customer instance, in E.164 format. If you do not specify a source
    phone number, you must specify a queue."""

    queue_id: Optional[str] = Field(default=UNSET, alias="QueueId")
    """The queue for the call. If you specify a queue, the phone displayed for caller ID is the phone number specified
    in the queue. If you do not specify a queue, the queue defined in the flow is used. If you do not specify a queue,
    you must specify a source phone number."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes, and can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, dash, and underscore characters."""

    answer_machine_detection_config: Optional[AnswerMachineDetectionConfig] = Field(
        default=UNSET, alias="AnswerMachineDetectionConfig"
    )
    campaign_id: Optional[str] = Field(default=UNSET, alias="CampaignId")
    """The campaign identifier of the outbound communication."""

    traffic_type: Optional[TrafficTypeOrStr] = Field(default=UNSET, alias="TrafficType")
    """Denotes the class of traffic. Calls with different traffic types are handled differently by Connect Customer. The
    default value is GENERAL. Use CAMPAIGN if EnableAnswerMachineDetection is set to true. For all other cases, use
    GENERAL."""

    outbound_strategy: Optional[OutboundStrategy] = Field(default=UNSET, alias="OutboundStrategy")
    ring_timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="RingTimeoutInSeconds")
    """The maximum time the outbound call will wait for the destination to answer the call, in seconds"""


class ContactOutboundVoiceRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    references: NotRequired[dict[str, ReferenceDict]]
    related_contact_id: NotRequired[str]
    destination_phone_number: str
    contact_flow_id: str
    instance_id: str
    client_token: NotRequired[str]
    source_phone_number: NotRequired[str]
    queue_id: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    answer_machine_detection_config: NotRequired[AnswerMachineDetectionConfigDict]
    campaign_id: NotRequired[str]
    traffic_type: NotRequired[TrafficTypeOrStr]
    outbound_strategy: NotRequired[OutboundStrategyDict]
    ring_timeout_in_seconds: NotRequired[int]
