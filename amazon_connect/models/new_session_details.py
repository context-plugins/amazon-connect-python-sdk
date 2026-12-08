from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_streaming_configuration import ChatStreamingConfiguration, ChatStreamingConfigurationDict
from .participant_details import ParticipantDetails, ParticipantDetailsDict


class NewSessionDetails(SdkBaseModel):
    supported_messaging_content_types: Optional[list[str]] = Field(
        default=UNSET, alias="SupportedMessagingContentTypes"
    )
    """The supported chat message content types. Supported types are text/plain, text/markdown, application/json,
    application/vnd.amazonaws.connect.message.interactive, and
    application/vnd.amazonaws.connect.message.interactive.response. Content types must always contain text/plain. You
    can then put any other supported type in the list. For example, all the following lists are valid because they
    contain text/plain: [text/plain, text/markdown, application/json], [text/markdown, text/plain], [text/plain,
    application/json, application/vnd.amazonaws.connect.message.interactive.response]."""

    participant_details: Optional[ParticipantDetails] = Field(default=UNSET, alias="ParticipantDetails")
    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """A custom key-value pair using an attribute map. The attributes are standard Connect Customer attributes. They can
    be accessed in flows just like any other contact attributes. There can be up to 32,768 UTF-8 bytes across all
    key-value pairs per contact. Attribute keys can include only alphanumeric, dash, and underscore characters."""

    streaming_configuration: Optional[ChatStreamingConfiguration] = Field(default=UNSET, alias="StreamingConfiguration")


class NewSessionDetailsDict(TypedDict):
    supported_messaging_content_types: NotRequired[list[str]]
    participant_details: NotRequired[ParticipantDetailsDict]
    attributes: NotRequired[dict[str, str]]
    streaming_configuration: NotRequired[ChatStreamingConfigurationDict]
