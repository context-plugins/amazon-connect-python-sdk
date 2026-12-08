from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_participant_connection_request import TypeParticipantConnectionRequestOrStr


class ParticipantConnectionRequest(SdkBaseModel):
    type_: Optional[list[TypeParticipantConnectionRequestOrStr]] = Field(default=UNSET, alias="Type")
    """Type of connection information required. If you need CONNECTION_CREDENTIALS along with marking participant as
    connected, pass CONNECTION_CREDENTIALS in Type."""

    connect_participant: Optional[bool] = Field(default=UNSET, alias="ConnectParticipant")
    """Amazon Connect Participant is used to mark the participant as connected for customer participant in message
    streaming, as well as for agent or manager participant in non-streaming chats."""


class ParticipantConnectionRequestDict(TypedDict):
    type_: NotRequired[list[TypeParticipantConnectionRequestOrStr]]
    connect_participant: NotRequired[bool]
