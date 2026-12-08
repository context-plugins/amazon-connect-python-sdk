from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_message import ChatMessage, ChatMessageDict
from .chat_streaming_configuration import ChatStreamingConfiguration, ChatStreamingConfigurationDict
from .enums.connection_type import ConnectionTypeOrStr
from .enums.disconnect_on_customer_exit import DisconnectOnCustomerExitOrStr
from .participant_configuration import ParticipantConfiguration, ParticipantConfigurationDict
from .participant_details import ParticipantDetails, ParticipantDetailsDict
from .persistent_chat import PersistentChat, PersistentChatDict
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict


class ContactChatRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow for initiating the chat. To see the ContactFlowId in the Connect Customer admin
    website, on the navigation menu go to Routing, Flows. Choose the flow. On the flow page, under the name of the flow,
    choose Show additional flow information. The ContactFlowId is the last part of the ARN, shown here in bold:
    arn:aws:connect:us-west-2:xxxxxxxxxxxx:instance/xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx/contact-flow/846ec553-a005-41c0-8341-xxxxxxxxxxxx"""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes. They can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, dash, and underscore characters."""

    participant_details: ParticipantDetails = Field(alias="ParticipantDetails")
    participant_configuration: Optional[ParticipantConfiguration] = Field(
        default=UNSET, alias="ParticipantConfiguration"
    )
    initial_message: Optional[ChatMessage] = Field(default=UNSET, alias="InitialMessage")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    chat_duration_in_minutes: Optional[int] = Field(default=UNSET, alias="ChatDurationInMinutes")
    """The total duration of the newly started chat session. If not specified, the chat session duration defaults to 25
    hour. The minimum configurable time is 60 minutes. The maximum configurable time is 10,080 minutes (7 days)."""

    supported_messaging_content_types: Optional[list[str]] = Field(
        default=UNSET, alias="SupportedMessagingContentTypes"
    )
    """The supported chat message content types. Supported types are text/plain, text/markdown, application/json,
    application/vnd.amazonaws.connect.message.interactive, and
    application/vnd.amazonaws.connect.message.interactive.response. Content types must always contain text/plain. You
    can then put any other supported type in the list. For example, all the following lists are valid because they
    contain text/plain: [text/plain, text/markdown, application/json], [text/markdown, text/plain], [text/plain,
    application/json, application/vnd.amazonaws.connect.message.interactive.response]. The type applicat"""

    persistent_chat: Optional[PersistentChat] = Field(default=UNSET, alias="PersistentChat")
    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The unique identifier for an Connect Customer contact. This identifier is related to the chat starting. You
    cannot provide data for both RelatedContactId and PersistentChat."""

    segment_attributes: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="SegmentAttributes")
    """A set of system defined key-value pairs stored on individual contact segments using an attribute map. The
    attributes are standard Connect Customer attributes. They can be accessed in flows. Attribute keys can include only
    alphanumeric, -, and _. This field can be used to show channel subtype, such as connect:Guide. The types
    application/vnd.amazonaws.connect.message.interactive and
    application/vnd.amazonaws.connect.message.interactive.response must be present in the SupportedMessagingContentTypes
    field of this API in order to set SegmentAttributes as { "connect:Subtype": {"valueString" : "conn"""

    customer_id: Optional[str] = Field(default=UNSET, alias="CustomerId")
    """The customer's identification number. For example, the CustomerId may be a customer number from your CRM."""

    disconnect_on_customer_exit: Optional[list[DisconnectOnCustomerExitOrStr]] = Field(
        default=UNSET, alias="DisconnectOnCustomerExit"
    )
    """A list of participant types to automatically disconnect when the end customer ends the chat session, allowing
    them to continue through disconnect flows such as surveys or feedback forms."""

    connection_types: Optional[list[ConnectionTypeOrStr]] = Field(default=UNSET, alias="ConnectionTypes")
    """The types of connection information to return in the response. This parameter is optional. To receive connection
    information, specify one or both of the following values: CONNECTION_CREDENTIALS: Returns a connection token.
    WEBSOCKET: Returns a websocket URL. WEBSOCKET and CONNECTION_CREDENTIALS are the values this operation acts on. No
    other value returns connection information. Request WEBSOCKET to get a URL the participant connects to directly. You
    do not need to call CreateParticipantConnection for it. Request CONNECTION_CREDENTIALS on its own and the response
    returns a connection token but"""

    chat_streaming_configuration: Optional[ChatStreamingConfiguration] = Field(
        default=UNSET, alias="ChatStreamingConfiguration"
    )


class ContactChatRequestDict(TypedDict):
    instance_id: str
    contact_flow_id: str
    attributes: NotRequired[dict[str, str]]
    participant_details: ParticipantDetailsDict
    participant_configuration: NotRequired[ParticipantConfigurationDict]
    initial_message: NotRequired[ChatMessageDict]
    client_token: NotRequired[str]
    chat_duration_in_minutes: NotRequired[int]
    supported_messaging_content_types: NotRequired[list[str]]
    persistent_chat: NotRequired[PersistentChatDict]
    related_contact_id: NotRequired[str]
    segment_attributes: NotRequired[dict[str, SegmentAttributeValueDict]]
    customer_id: NotRequired[str]
    disconnect_on_customer_exit: NotRequired[list[DisconnectOnCustomerExitOrStr]]
    connection_types: NotRequired[list[ConnectionTypeOrStr]]
    chat_streaming_configuration: NotRequired[ChatStreamingConfigurationDict]
