from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allowed_capabilities import AllowedCapabilities, AllowedCapabilitiesDict
from .participant_details import ParticipantDetails, ParticipantDetailsDict
from .reference import Reference, ReferenceDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict


class ContactWebrtcRequest(SdkBaseModel):
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes, and can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, -, and _ characters."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. The token is valid for 7 days after creation. If a contact is already started, the contact ID
    is returned."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow for the call. To see the ContactFlowId in the Connect Customer admin website, on the
    navigation menu go to Routing, Flows. Choose the flow. On the flow page, under the name of the flow, choose Show
    additional flow information. The ContactFlowId is the last part of the ARN, shown here in bold:
    arn:aws:connect:us-west-2:xxxxxxxxxxxx:instance/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx/contact-flow/846ec553-a005-41c0-8341-xxxxxxxxxxxx"""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    allowed_capabilities: Optional[AllowedCapabilities] = Field(default=UNSET, alias="AllowedCapabilities")
    participant_details: ParticipantDetails = Field(alias="ParticipantDetails")
    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The unique identifier for an Connect Customer contact. This identifier is related to the contact starting."""

    references: Optional[dict[str, Reference]] = Field(default=UNSET, alias="References")
    """A formatted URL that is shown to an agent in the Contact Control Panel (CCP). Tasks can have the following
    reference types at the time of creation: URL | NUMBER | STRING | DATE | EMAIL. ATTACHMENT is not a supported
    reference type during task creation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the task that is shown to an agent in the Contact Control Panel (CCP)."""

    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A map of system-defined attributes for the WebRTC contact segment. Use the connect:Subtype attribute to specify
    the channel subtype, such as connect:WebRTC."""


class ContactWebrtcRequestDict(TypedDict):
    attributes: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    contact_flow_id: str
    instance_id: str
    allowed_capabilities: NotRequired[AllowedCapabilitiesDict]
    participant_details: ParticipantDetailsDict
    related_contact_id: NotRequired[str]
    references: NotRequired[dict[str, ReferenceDict]]
    description: NotRequired[str]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
