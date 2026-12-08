from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_token_credentials import ParticipantTokenCredentials, ParticipantTokenCredentialsDict


class CreateParticipantResponse(SdkBaseModel):
    participant_credentials: Optional[ParticipantTokenCredentials] = Field(
        default=UNSET, alias="ParticipantCredentials"
    )
    participant_id: Optional[str] = Field(default=UNSET, alias="ParticipantId")
    """The identifier for a chat participant. The participantId for a chat participant is the same throughout the chat
    lifecycle."""


class CreateParticipantResponseDict(TypedDict):
    participant_credentials: NotRequired[ParticipantTokenCredentialsDict]
    participant_id: NotRequired[str]
