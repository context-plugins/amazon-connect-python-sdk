from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_credentials import ConnectionCredentials, ConnectionCredentialsDict
from .websocket import Websocket, WebsocketDict


class StartChatContactResponse(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of this contact within the Connect Customer instance."""

    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The identifier for a chat participant. The participantId for a chat participant is the same throughout the chat
    lifecycle."""

    participant_token: Optional[str] = Field(default=UNSET, alias="ParticipantToken")
    """The token used by the chat participant to call CreateParticipantConnection. The participant token is valid for
    the lifetime of a chat participant."""

    continued_from_contact_id: Optional[str] = Field(default=UNSET, alias="ContinuedFromContactId")
    """The contactId from which a persistent chat session is started. This field is populated only for persistent
    chats."""

    connection_credentials: Optional[ConnectionCredentials] = Field(default=UNSET, alias="ConnectionCredentials")
    websocket: Optional[Websocket] = Field(default=UNSET, alias="Websocket")
    streaming_id: Optional[str] = Field(default=UNSET, alias="StreamingId")
    """The identifier of the streaming configuration enabled with the chat. Returned only when the request sets
    ChatStreamingConfiguration. Use this value to call StopContactStreaming."""


class StartChatContactResponseDict(TypedDict):
    contact_id: NotRequired[str]
    participant_id: NotRequired[str]
    participant_token: NotRequired[str]
    continued_from_contact_id: NotRequired[str]
    connection_credentials: NotRequired[ConnectionCredentialsDict]
    websocket: NotRequired[WebsocketDict]
    streaming_id: NotRequired[str]
