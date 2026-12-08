from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment_item import AttachmentItem, AttachmentItemDict
from .enums.participant_role_amazon_connect_service_participant_api import (
    ParticipantRoleAmazonConnectServiceParticipantApiOrStr,
)
from .enums.type_item import TypeItemOrStr
from .message_metadata import MessageMetadata, MessageMetadataDict


class Item(SdkBaseModel):
    absolute_time: Optional[str] = Field(default=UNSET, alias="AbsoluteTime")
    """The time when the message or event was sent. It's specified in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For
    example, 2019-11-08T02:41:28.172Z."""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The content of the message or event."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """The type of content of the item."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the item."""

    type_: Optional[TypeItemOrStr] = Field(default=UNSET, alias="Type")
    """Type of the item: message or event."""

    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The ID of the sender in the session."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The chat display name of the sender."""

    participant_role: Optional[ParticipantRoleAmazonConnectServiceParticipantApiOrStr] = Field(
        default=UNSET, alias="ParticipantRole"
    )
    """The role of the sender. For example, is it a customer, agent, or system."""

    attachments: Optional[list[AttachmentItem]] = Field(default=UNSET, alias="Attachments")
    """Provides information about the attachments."""

    message_metadata: Optional[MessageMetadata] = Field(default=UNSET, alias="MessageMetadata")
    related_contact_id: Optional[str] = Field(default=UNSET, alias="RelatedContactId")
    """The contactId on which the transcript item was originally sent. This field is only populated for persistent chats
    when the transcript item is from the past chat session. For more information, see Enable persistent chat."""

    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The contactId on which the transcript item was originally sent. This field is populated only when the transcript
    item is from the current chat session."""


class ItemDict(TypedDict):
    absolute_time: NotRequired[str]
    content: NotRequired[str]
    content_type: NotRequired[str]
    id: NotRequired[str]
    type_: NotRequired[TypeItemOrStr]
    participant_id: NotRequired[str]
    display_name: NotRequired[str]
    participant_role: NotRequired[ParticipantRoleAmazonConnectServiceParticipantApiOrStr]
    attachments: NotRequired[list[AttachmentItemDict]]
    message_metadata: NotRequired[MessageMetadataDict]
    related_contact_id: NotRequired[str]
    contact_id: NotRequired[str]
