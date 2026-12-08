from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_message import ChatMessage, ChatMessageDict
from .endpoint import Endpoint, EndpointDict
from .participant_details import ParticipantDetails, ParticipantDetailsDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict
from .templated_message_config import TemplatedMessageConfig, TemplatedMessageConfigDict


class ContactOutboundChatRequest(SdkBaseModel):
    source_endpoint: Endpoint = Field(alias="SourceEndpoint")
    destination_endpoint: Endpoint = Field(alias="DestinationEndpoint")
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    segment_attributes: dict[str, SegmentAttributeValue] = Field(alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments using an attribute map. The
    attributes are standard Connect Customer attributes. They can be accessed in flows. Attribute keys can include only
    alphanumeric, -, and _. This field can be used to show channel subtype, such as connect:SMS and connect:WhatsApp."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes, and can
    be accessed in flows just like any other contact attributes."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow for the call. To see the ContactFlowId in the Connect Customer console user interface,
    on the navigation menu go to Routing, Contact Flows. Choose the flow. On the flow page, under the name of the flow,
    choose Show additional flow information. The ContactFlowId is the last part of the ARN, shown here in bold:
    arn:aws:connect:us-west-2:xxxxxxxxxxxx:instance/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx/contact-flow/123ec456-a007-89c0-1234-xxxxxxxxxxxx"""

    chat_duration_in_minutes: Optional[int] = Field(default=UNSET, alias="ChatDurationInMinutes")
    """The total duration of the newly started chat session. If not specified, the chat session duration defaults to 25
    hour. The minimum configurable time is 60 minutes. The maximum configurable time is 10,080 minutes (7 days)."""

    participant_details: Optional[ParticipantDetails] = Field(default=UNSET, alias="ParticipantDetails")
    initial_system_message: Optional[ChatMessage] = Field(default=UNSET, alias="InitialSystemMessage")
    initial_templated_system_message: Optional[TemplatedMessageConfig] = Field(
        default=UNSET, alias="InitialTemplatedSystemMessage"
    )
    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The unique identifier for an Connect Customer contact. This identifier is related to the contact starting."""

    supported_messaging_content_types: Optional[list[str]] = Field(
        default=UNSET, alias="SupportedMessagingContentTypes"
    )
    """The supported chat message content types. Supported types are: text/plain text/markdown application/json,
    application/vnd.amazonaws.connect.message.interactive application/vnd.amazonaws.connect.message.interactive.response
    Content types must always contain text/plain. You can then put any other supported type in the list. For example,
    all the following lists are valid because they contain text/plain: [text/plain, text/markdown, application/json]
    [text/markdown, text/plain] [text/plain, application/json,
    application/vnd.amazonaws.connect.message.interactive.response]"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs. The token is valid for 7 days after creation. If a contact is already started, the contact ID
    is returned."""


class ContactOutboundChatRequestDict(TypedDict):
    source_endpoint: EndpointDict
    destination_endpoint: EndpointDict
    instance_id: str
    segment_attributes: dict[str, SegmentAttributeValueDict]
    attributes: NotRequired[dict[str, str]]
    contact_flow_id: str
    chat_duration_in_minutes: NotRequired[int]
    participant_details: NotRequired[ParticipantDetailsDict]
    initial_system_message: NotRequired[ChatMessageDict]
    initial_templated_system_message: NotRequired[TemplatedMessageConfigDict]
    related_contact_id: NotRequired[str]
    supported_messaging_content_types: NotRequired[list[str]]
    client_token: NotRequired[str]
