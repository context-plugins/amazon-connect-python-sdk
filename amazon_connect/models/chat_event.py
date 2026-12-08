from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_chat_event import TypeChatEventOrStr


class ChatEvent(SdkBaseModel):
    type_: TypeChatEventOrStr = Field(alias="Type")
    """Type of chat integration event."""

    content_type: Optional[str] = Field(default=UNSET, alias="ContentType")
    """Type of content. This is required when Type is MESSAGE or EVENT. For allowed message content types, see the
    ContentType parameter in the SendMessage topic in the Connect Customer Participant Service API Reference. For
    allowed event content types, see the ContentType parameter in the SendEvent topic in the Connect Customer
    Participant Service API Reference."""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    """Content of the message or event. This is required when Type is MESSAGE and for certain ContentTypes when Type is
    EVENT. For allowed message content, see the Content parameter in the SendMessage topic in the Connect Customer
    Participant Service API Reference. For allowed event content, see the Content parameter in the SendEvent topic in
    the Connect Customer Participant Service API Reference."""


class ChatEventDict(TypedDict):
    type_: TypeChatEventOrStr
    content_type: NotRequired[str]
    content: NotRequired[str]
