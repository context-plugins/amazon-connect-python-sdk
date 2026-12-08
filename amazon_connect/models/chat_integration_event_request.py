from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_event import ChatEvent, ChatEventDict
from .new_session_details import NewSessionDetails, NewSessionDetailsDict


class ChatIntegrationEventRequest(SdkBaseModel):
    source_id: str = Field(alias="SourceId")
    """External identifier of chat customer participant, used in part to uniquely identify a chat. For SMS, this is the
    E164 phone number of the chat customer participant."""

    destination_id: str = Field(alias="DestinationId")
    """Chat system identifier, used in part to uniquely identify chat. This is associated with the Connect Customer
    instance and flow to be used to start chats. For Server Migration Service, this is the phone number destination of
    inbound Server Migration Service messages represented by an Amazon Web Services End User Messaging phone number
    ARN."""

    subtype: Optional[str] = Field(default=UNSET, alias="Subtype")
    """Classification of a channel. This is used in part to uniquely identify chat. Valid value: ["connect:sms",
    connect:"WhatsApp"]"""

    event: ChatEvent = Field(alias="Event")
    new_session_details: Optional[NewSessionDetails] = Field(default=UNSET, alias="NewSessionDetails")


class ChatIntegrationEventRequestDict(TypedDict):
    source_id: str
    destination_id: str
    subtype: NotRequired[str]
    event: ChatEventDict
    new_session_details: NotRequired[NewSessionDetailsDict]
