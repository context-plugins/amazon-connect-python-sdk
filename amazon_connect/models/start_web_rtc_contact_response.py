from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_data import ConnectionData, ConnectionDataDict


class StartWebRtcContactResponse(SdkBaseModel):
    connection_data: Optional[ConnectionData] = Field(default=UNSET, alias="ConnectionData")
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The identifier for a contact participant. The ParticipantId for a contact participant is the same throughout the
    contact lifecycle."""

    participant_token: Optional[str] = Field(default=UNSET, alias="ParticipantToken")
    """The token used by the contact participant to call the CreateParticipantConnection API. The participant token is
    valid for the lifetime of a contact participant."""


class StartWebRtcContactResponseDict(TypedDict):
    connection_data: NotRequired[ConnectionDataDict]
    contact_id: NotRequired[str]
    participant_id: NotRequired[str]
    participant_token: NotRequired[str]
